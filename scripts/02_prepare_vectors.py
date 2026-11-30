"""Découpe et normalise les couches Natural Earth 1:10m (WGS84) sur l'emprise de l'atlas.
Aucune géométrie n'est redessinée : sélection, découpage à l'emprise, dissolution HK/Macao/Taïwan au niveau pays."""
import json, os, sys
import geopandas as gpd, pandas as pd
from shapely.geometry import box
from shapely.validation import explain_validity
sys.path.insert(0, os.path.dirname(__file__))
from common import *
clip = box(*BBOX)
rep = {'layers': {}}
def load(n):
    g = gpd.read_file(os.path.join(NE, n + '.shp'))
    assert g.crs.to_epsg() == 4326, n
    return g
def save(g, name, note=''):
    inv = int((~g.geometry.is_valid).sum())
    if inv:
        g['geometry'] = g.geometry.make_valid()
    g = g[~g.geometry.is_empty]
    g.to_file(os.path.join(PROC, name + '.geojson'), driver='GeoJSON')
    rep['layers'][name] = {'features': len(g), 'invalid_before_fix': inv, 'bounds': [round(v, 3) for v in g.total_bounds], 'note': note}
    print(name, len(g), 'invalid', inv)
# Pays (convention Natural Earth « de facto »)
c = load('ne_10m_admin_0_countries')
c = c[c.intersects(clip)].copy()
c = c[['ADM0_A3', 'NAME', 'NAME_FR', 'SOVEREIGNT', 'TYPE', 'NOTE_ADM0', 'geometry']].rename(columns=str.lower)
c['geometry'] = c.geometry.intersection(clip)
save(c, 'countries', 'Natural Earth admin-0 v5.x, convention de facto (contrôle effectif)')
# Provinces chinoises + Taïwan, HK, Macao (dissous)
a = load('ne_10m_admin_1_states_provinces')
cn = a[a.adm0_a3 == 'CHN'][['iso_3166_2', 'name', 'name_fr', 'name_zh', 'type_en', 'geometry']].copy()
cn['statut'] = cn['type_en'].fillna('Îles (statut contesté)')
others = []
for code, nm, nzh, st in [('HKG', 'Hong Kong', '香港', 'Région administrative spéciale'), ('MAC', 'Macao', '澳門', 'Région administrative spéciale'), ('TWN', 'Taïwan', '臺灣', 'Administration de Taipei (statut contesté)')]:
    g = a[a.adm0_a3 == code].dissolve()
    others.append(gpd.GeoDataFrame({'iso_3166_2': [code], 'name': [nm], 'name_fr': [nm], 'name_zh': [nzh], 'type_en': [None], 'statut': [st]}, geometry=[g.geometry.iloc[0]], crs=4326))
prov = pd.concat([cn] + others, ignore_index=True)
prov = gpd.GeoDataFrame(prov, crs=4326)
save(prov, 'provinces', 'Natural Earth admin-1 ; HK, Macao, Taïwan dissous au niveau entité')
# Limites admin-1 (lignes) en Chine
l = load('ne_10m_admin_1_states_provinces_lines')
l = l[l.ADM0_A3 == 'CHN'][['ADM0_A3', 'NAME', 'geometry']] if 'ADM0_A3' in l.columns else l[l.adm0_a3 == 'CHN']
save(l, 'province_lines', 'Natural Earth admin-1 lines (Chine)')
# Frontières terrestres
b = load('ne_10m_admin_0_boundary_lines_land')
b = b[b.intersects(clip)][['FEATURECLA', 'NAME', 'geometry']].rename(columns=str.lower)
save(b, 'boundaries_land', 'Natural Earth admin-0 boundary lines land')
d = load('ne_10m_admin_0_boundary_lines_disputed_areas')
d = d[d.intersects(clip)][['FEATURECLA', 'NAME', 'geometry']].rename(columns=str.lower)
save(d, 'boundaries_disputed', 'Natural Earth lignes de limites contestées')
da = load('ne_10m_admin_0_disputed_areas')
da = da[da.intersects(clip)][['NAME', 'ADMIN', 'SOVEREIGNT', 'NOTE_BRK', 'BRK_NAME', 'geometry']].rename(columns=str.lower)
save(da, 'disputed_areas', 'Natural Earth zones contestées (administration / revendication)')
# Physique
for n, out, cols in [('ne_10m_coastline', 'coastline', ['featurecla']), ('ne_10m_land', 'land', ['featurecla']), ('ne_10m_minor_islands', 'minor_islands', ['featurecla']),
                     ('ne_10m_lakes', 'lakes', ['name', 'name_fr', 'scalerank']), ('ne_10m_rivers_lake_centerlines', 'rivers', ['name', 'name_fr', 'name_zh', 'scalerank', 'featurecla']),
                     ('ne_10m_geography_regions_polys', 'regions_physical', ['name', 'name_fr', 'name_zh', 'featurecla', 'scalerank']),
                     ('ne_10m_geography_regions_elevation_points', 'peaks', ['name', 'name_fr', 'elevation', 'featurecla']),
                     ('ne_10m_geography_marine_polys', 'marine', ['name', 'name_fr', 'featurecla', 'scalerank'])]:
    g = load(n); g.columns = [x.lower() if x != 'geometry' else x for x in g.columns]
    g = g[g.intersects(clip)].copy()
    keep = [k for k in cols if k in g.columns]
    g = g[keep + ['geometry']]
    if n in ('ne_10m_land', 'ne_10m_coastline', 'ne_10m_minor_islands'):
        g['geometry'] = g.geometry.intersection(clip)
    save(g, out)
# Villes Natural Earth
p = load('ne_10m_populated_places'); p.columns = [x.lower() if x != 'geometry' else x for x in p.columns]
p = p[p.intersects(clip)][['name', 'name_fr', 'name_zh', 'adm0_a3', 'adm1name', 'featurecla', 'pop_max', 'scalerank', 'latitude', 'longitude', 'ne_id', 'wikidataid', 'geometry']]
save(p, 'ne_places')
json.dump(rep, open(os.path.join(PROC, 'vectors_report.json'), 'w'), indent=1, ensure_ascii=False)
