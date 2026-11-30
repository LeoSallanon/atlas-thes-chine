"""Construit la base canonique unique (data/tea/*.csv) vers :
 - data/processed/atlas.json (consommé par le PDF ET le site)
 - data/processed/tea_places.geojson, places.geojson
 - reports/db_checks.json (contrôles d’intégrité et SIG)"""
import os, sys, csv, json, math
import numpy as np, geopandas as gpd, rasterio
from shapely.geometry import Point
sys.path.insert(0, os.path.dirname(__file__))
from common import *
def rd(n): return list(csv.DictReader(open(os.path.join(TEA, n), encoding='utf-8')))
teas, places, tp, sources, claims = rd('teas.csv'), rd('places.csv'), rd('tea_place.csv'), rd('sources.csv'), rd('claims.csv')
errors, warns = [], []
T = {t['tea_id']: t for t in teas}; P = {p['place_id']: p for p in places}; S = {s['source_id']: s for s in sources}
# --- intégrité
if len(T) != len(teas): errors.append('IDs thé dupliqués')
if len(P) != len(places): errors.append('IDs lieu dupliqués')
for r in tp:
    if r['tea_id'] not in T: errors.append(f"tea_place: thé inconnu {r['tea_id']}")
    if r['place_id'] not in P: errors.append(f"tea_place: lieu inconnu {r['place_id']}")
    if r['source_id'] and r['source_id'] not in S: errors.append(f"tea_place: source inconnue {r['source_id']}")
for t in teas:
    for k in ('origin_sources', 'age_sources'):
        for s in filter(None, t[k].split(';')):
            if s not in S: errors.append(f"{t['tea_id']}.{k}: source inconnue {s}")
    if not any(r['tea_id'] == t['tea_id'] for r in tp): errors.append(f"{t['tea_id']} sans lieu")
    if t['family'] not in json.load(open(os.path.join(ROOT, 'styles/tokens.json')))['families']: errors.append(f"{t['tea_id']} famille inconnue")
for c in claims:
    if c['source_id'] not in S: errors.append(f"claim {c['claim_id']} source inconnue")
    if c['tea_id'] not in T: errors.append(f"claim {c['claim_id']} thé inconnu")
    if len(c['quote'].split()) > 25: warns.append(f"claim {c['claim_id']} citation > 25 mots")
# --- couverture du corpus d’origine (THE_INPUT.md) : 51 entrées attendues
if len(teas) != 51: errors.append(f'{len(teas)} entrées au lieu de 51')
# --- SIG : coordonnées, point-dans-province
prov = gpd.read_file(os.path.join(PROC, 'provinces.geojson'))
dem = rasterio.open(os.path.join(PROC, 'dem_glo90_0p01deg.tif'))
kg = rasterio.open(os.path.join(PROC, 'koppen_rubel_100s.tif')); codes = json.load(open(os.path.join(PROC, 'koppen_codes.json')))
PMAP = {'Taïwan': 'Taïwan'}
gis = []
for p in places:
    if p['geom_kind'] != 'point':
        p['lon'] = p['lat'] = None; continue
    lon, lat = float(p['lon']), float(p['lat'])
    ok = math.isfinite(lon) and math.isfinite(lat) and BBOX[0] <= lon <= BBOX[2] and BBOX[1] <= lat <= BBOX[3]
    if not ok: errors.append(f"{p['place_id']} hors emprise")
    pt = Point(lon, lat)
    hit = prov[prov.contains(pt)]
    pname = hit.iloc[0]['name_fr'] if len(hit) else None
    expected = p['province'].split(' (')[0]
    if p['country_code'] == 'TW': expected = 'Taïwan'
    match = pname is not None and (pname == expected or (pname or '').startswith(expected))
    if not match: errors.append(f"{p['place_id']} : point dans « {pname} », attendu « {expected} »")
    z = next(dem.sample([(lon, lat)]))[0]
    k = int(next(kg.sample([(lon, lat)]))[0])
    p['lon'], p['lat'] = lon, lat
    p['dem_m'] = None if np.isnan(z) else int(round(float(z)))
    p['koppen'] = codes.get(str(k))
    p['province_check'] = pname
    gis.append({'place_id': p['place_id'], 'province_ne': pname, 'expected': expected, 'match': match, 'dem_1km_m': p['dem_m'], 'koppen': p['koppen']})
# --- exports
for t in teas:
    t['display_no'] = int(t['display_no']); t['original_class'] = int(t['original_class'])
    t['age_reviewed_class'] = int(t['age_reviewed_class']) if t['age_reviewed_class'] else None
    t['places'] = [dict(place_id=r['place_id'], role=r['role'], source_id=r['source_id'] or None) for r in tp if r['tea_id'] == t['tea_id']]
for p in places:
    p['spatial_precision_km'] = float(p['spatial_precision_km']) if p['spatial_precision_km'] else None
tokens = json.load(open(os.path.join(ROOT, 'styles/tokens.json')))
atlas = dict(meta=dict(title='Atlas des thés de Chine — Terroirs, climat et maturation', built=os.environ.get('ATLAS_DATE', '2026-11-30'),
                       crs_storage='EPSG:4326', projection_pdf=ALBERS,
                       disclaimer='La classification de durée ne constitue ni un conseil de sécurité alimentaire, ni une date limite de consommation, ni une garantie de bonification.'),
             teas=teas, places=places, sources=sources, claims=claims, tokens=tokens)
json.dump(atlas, open(os.path.join(PROC, 'atlas.json'), 'w'), ensure_ascii=False, indent=1)
feats = []
for t in teas:
    for r in t['places']:
        p = P[r['place_id']]
        if p['geom_kind'] != 'point': continue
        feats.append({'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [p['lon'], p['lat']]},
                      'properties': {'tea_id': t['tea_id'], 'no': t['display_no'], 'name': t['name_fr'], 'family': t['family'], 'scented': t['scented'],
                                     'cls': t['original_class'], 'cls_rev': t['age_reviewed_class'], 'status': t['age_evidence_status'], 'place_id': p['place_id'],
                                     'place': p['name_fr'], 'role': r['role'], 'precision_km': p['spatial_precision_km'], 'conf': t['origin_confidence']}})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(PROC, 'tea_places.geojson'), 'w'), ensure_ascii=False)
pf = [{'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [p['lon'], p['lat']]}, 'properties': {k: v for k, v in p.items() if k not in ('lon', 'lat')}} for p in places if p['geom_kind'] == 'point']
json.dump({'type': 'FeatureCollection', 'features': pf}, open(os.path.join(PROC, 'places.geojson'), 'w'), ensure_ascii=False)
os.makedirs(REPORTS, exist_ok=True)
rep = dict(teas=len(teas), places=len(places), tea_place=len(tp), sources=len(sources), claims=len(claims), point_features=len(feats), errors=errors, warnings=warns, gis=gis,
           status_counts={s: sum(1 for t in teas if t['age_evidence_status'] == s) for s in sorted(set(t['age_evidence_status'] for t in teas))})
json.dump(rep, open(os.path.join(REPORTS, 'db_checks.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in rep.items() if k != 'gis'}, ensure_ascii=False, indent=1))
sys.exit(1 if errors else 0)
