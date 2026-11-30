"""Génère les rapports à partir de la base canonique et des journaux de traitement :
reports/tea_audit.md, reports/sources_licences.md, reports/gis_report.md."""
import os, sys, json, csv, hashlib, collections, datetime
sys.path.insert(0, os.path.dirname(__file__))
from common import *

A = json.load(open(os.path.join(PROC, 'atlas.json')))
CHK = json.load(open(os.path.join(REPORTS, 'db_checks.json')))
FAM = A['tokens']['families']; AGE = A['tokens']['age_classes']
P = {p['place_id']: p for p in A['places']}
S = {s['source_id']: s for s in A['sources']}
CL = collections.defaultdict(list)
for c in A['claims']: CL[c['tea_id']].append(c)
today = A['meta']['built']
def md(s): return str(s if s is not None else '').replace('|', '\\|').replace('\n', ' ')

# ------------------------------------------------------------------ audit des thés
st = collections.Counter(t['age_evidence_status'] for t in A['teas'])
conf = collections.Counter(t['origin_confidence'] for t in A['teas'])
rev = sum(1 for t in A['teas'] if t['age_reviewed_class'])
geo = collections.Counter()
for t in A['teas']:
    kinds = {P[r['place_id']]['geom_kind'] for r in t['places'] if r['place_id'] in P}
    geo['point' if 'point' in kinds else 'région seulement'] += 1
L = [f'# Audit des 51 entrées de la liste fournie', '',
     f'Édition du {today}. Généré par `scripts/40_reports.py` à partir de `data/tea/*.csv` (base canonique, aussi utilisée par la planche PDF et le site).', '',
     '## Méthode', '',
     '- La liste d’origine (produite par IA) est conservée telle quelle dans les champs `original_*` : libellé, classe de durée (1 à 6), texte et région. Elle est traitée comme une hypothèse de travail.',
     '- Chaque entrée a été confrontée à des sources consultées le 2026-11-30 (texte juridique des IG UE–Chine, autorités IG, encyclopédies, presse, études de conservation). Les extraits retenus sont des citations courtes (≤ 25 mots) consignées dans `data/tea/claims.csv`, avec le niveau de soutien (étaye, partiel, indice, contredit, non retenu).',
     '- La **classe révisée** n’est renseignée que lorsqu’une source la soutient ; sinon elle reste vide (« non établie »). La planche et le site affichent la classe d’origine, codée par le statut de preuve (bordure).',
     '- Les sources commerciales sont étiquetées « indice (commercial) » et ne suffisent jamais seules à établir une origine ou une durée.',
     '- Localisation : point uniquement quand un lieu nommé a des coordonnées sourcées (GeoNames via cities.json, coordonnées d’articles Wikipédia) ; la précision spatiale (km) est indiquée. Aucune aire de production n’a de contour publié exploitable : aucune n’est dessinée.', '',
     '## Synthèse', '',
     f'- Statut de la durée : ' + ', '.join(f'{k} = {v}' for k, v in st.most_common()) + '.',
     f'- Classe révisée établie : {rev} / 51 (thés verts, pour lesquels les études de conservation soutiennent une consommation dans l’année).',
     f'- Confiance sur l’origine : ' + ', '.join(f'{k} = {v}' for k, v in conf.most_common()) + '.',
     f'- Localisation : ' + ', '.join(f'{k} = {v}' for k, v in geo.most_common()) + f' ; {CHK["point_features"]} couples thé × lieu ponctuels cartographiés.',
     '- Affirmations « quasi illimité » et « pic à 15–30 ans » : **non démontrées** par les études consultées (les séries publiées couvrent 0 à 16 ans pour le thé blanc, 1 à 10 ans pour le pu’er cru). « Quasi illimité » n’est cité qu’entre guillemets, comme texte d’origine.',
     '- Aucune classe n’est un conseil de sécurité alimentaire, une date limite ni une garantie de bonification.', '',
     '## Corrections et contradictions notables', '']
for t in A['teas']:
    if t['corrections']:
        L.append(f'- **{t["display_no"]}. {t["name_fr"]}** — {t["corrections"]}')
for c in A['claims']:
    if c['support'] in ('contredit', 'non retenu'):
        t = next(x for x in A['teas'] if x['tea_id'] == c['tea_id'])
        L.append(f'- **{t["display_no"]}. {t["name_fr"]}** — {c["support"]} : {c["statement_fr"]} ({S[c["source_id"]]["short"]}).')
for t in A['teas']:
    if t['age_evidence_status'] == 'contesté':
        L.append(f'- **{t["display_no"]}. {t["name_fr"]}** — durée contestée : {t["storage_conditions_note"]}')
L += ['', '## Tableau de synthèse', '',
      '| N° | Liste d’origine | Nom normalisé | Famille | Classe d’origine | Classe révisée | Statut durée | Confiance origine | Lieux (précision) |',
      '|---:|---|---|---|---|---|---|---|---|']
for t in A['teas']:
    pl = '; '.join(f'{P[r["place_id"]]["name_fr"]} ({"±" + str(int(P[r["place_id"]]["spatial_precision_km"])) + " km" if P[r["place_id"]]["geom_kind"] == "point" else "région, non cartographié"})' for r in t['places'] if r['place_id'] in P)
    L.append(f'| {t["display_no"]} | {md(t["original_label"])} | {md(t["name_fr"])} | {md(FAM[t["family"]]["label"])}{" (" + t["scented"] + ")" if t["scented"] else ""} | {t["original_class"]} ({AGE[str(t["original_class"])]}) | '
             f'{str(t["age_reviewed_class"]) + " (" + AGE[str(t["age_reviewed_class"])] + ")" if t["age_reviewed_class"] else "non établie"} | {t["age_evidence_status"]} | {t["origin_confidence"]} | {md(pl)} |')
L += ['', '## Fiches détaillées', '']
for t in A['teas']:
    L += [f'### {t["display_no"]}. {t["name_fr"]} — {t["name_zh"]} ({t["name_pinyin"]})', '',
          f'- Liste d’origine : « {t["original_label"]} », classe {t["original_class"]}, texte « {t["original_text"]} », région « {t["original_region"]} ».',
          f'- Normalisation : famille {FAM[t["family"]]["label"]}{", parfumé (" + t["scented"] + ")" if t["scented"] else ""} ; procédé : {t["processing"]} ; nature : {t["product_kind"]}{" ; alias : " + t["aliases"] if t["aliases"] else ""}.',
          f'- Durée : statut **{t["age_evidence_status"]}** ; classe révisée : {t["age_reviewed_class"] or "non établie"} ; {t["storage_conditions_note"]} Sources : {t["age_sources"] or "aucune"}.',
          f'- Origine : confiance {t["origin_confidence"]} ; sources : {t["origin_sources"] or "aucune"}. {t["notes_public"]}']
    if t['corrections']: L.append(f'- Corrections : {t["corrections"]}')
    for r in t['places']:
        p = P.get(r['place_id'])
        if not p: continue
        if p['geom_kind'] == 'point':
            L.append(f'- Lieu « {p["name_fr"]} » ({r["role"]}) : {p["lat"]:.4f} N, {p["lon"]:.4f} E, précision ≈ {p["spatial_precision_km"]:g} km, source {p["coord_source_id"]} ({p["coord_detail"]}). Contrôle : province NE = {p.get("province_check")}, MNE ≈ {p.get("dem_m")} m, Köppen {p.get("koppen")}.')
        else:
            L.append(f'- Lieu « {p["name_fr"]} » ({r["role"]}) : lien régional, sans point ni contour établi — non cartographié.')
    for c in CL[t['tea_id']]:
        L.append(f'  - [{c["claim_id"]}] {c["field"]} — {c["statement_fr"]} — « {c["quote"]} » ({c["source_id"]}, {c["support"]}, confiance {c["confidence"]})')
    L.append('')
L += ['## Points restant à vérifier', '',
      '- Coordonnées propres des villages et bourgs (Longjing, Dongshan, Mengding, Liubao, Tongmu, Lishan, Fenghuang) : non obtenues d’une source consultable ; points représentatifs au niveau de la ville ou du xian, précision affichée.',
      '- Localisation fine de Taiping Houkui, Jin Jun Mei (Tongmu), Dian Hong de Fengqing et Liu Bao (bourg de Liubao, xian de Cangwu) à confirmer sur sources primaires (registres CNIPA des IG, annuaires locaux).',
      '- Durées longues (classes 5–6) : aucune étude publiée consultée ne couvre plus de 16 ans ; ces classes restent « non documentées » ou « contestées ».',
      '- Référence au Journal officiel de l’accord UE–Chine (L 407 du 3.12.2020 selon FAOLEX ; CELEX 22020A1204(01)) : à confirmer sur EUR-Lex, non joignable depuis l’environnement de production.']
open(os.path.join(REPORTS, 'tea_audit.md'), 'w').write('\n'.join(L) + '\n')

# ------------------------------------------------------------------ registre des sources et licences
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()
def sh(p): return sha(os.path.join(ROOT, p)) if os.path.exists(os.path.join(ROOT, p)) else 'absent'
R = ['# Registre des sources et licences', '', f'Édition du {today}. Empreintes SHA-256 complètes des fichiers bruts : `data/raw_manifest.sha256` (vérification : `sha256sum -c data/raw_manifest.sha256`).', '',
     '## Données géographiques et scientifiques', '',
     '| Jeu de données | Version / date | Accès | Licence | Usage | Empreinte (extrait) |', '|---|---|---|---|---|---|',
     f'| Natural Earth 1:10m (pays, admin-1, limites, zones contestées, côtes, terres, îles, lacs, fleuves, régions, mers, lieux habités) | dépôt nvkelso/natural-earth-vector, branche master, VERSION 5.2.0-pre, téléchargé le 2026-11-30 | https://github.com/nvkelso/natural-earth-vector | Domaine public | Fond vectoriel PDF et web, contrôle point-dans-province | countries.shp `{sh("data/raw/naturalearth/ne_10m_admin_0_countries.shp")[:16]}…` |',
     '| Copernicus DEM GLO-90 (COP-DEM_GLO-90-DGED) | 3 112 tuiles COG, lues par aperçus et agrégées à 0,01° (moyenne) le 2026-11-30 | https://copernicus-dem-90m.s3.amazonaws.com/ (AWS Open Data) | Licence Copernicus DEM GLO-90 : utilisation et redistribution libres et gratuites avec mention « © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved » | Teintes hypsométriques, estompage, altitude des points | mosaïque `dem_glo90_0p01deg.tif` (dérivé, non versionné) |',
     f'| Köppen–Geiger, grille 100″ (Rubel F., Brugger K., Haslinger K., Auer I., 2017 ; période 1986–2010, à confirmer) | fichier `kmz_int_reshape.png` de la roue PyPI kgcpy 1.1.8 | https://pypi.org/project/kgcpy/ | Paquet kgcpy sous licence MIT ; la grille d’origine est publiée par ses auteurs pour usage scientifique — **licence de redistribution de la grille à confirmer** avant republication des rasters dérivés | Carte climatique, limite C dérivée, classe Köppen des points | kgcpy wheel `{sh("data/raw/koppen/kgcpy-1.1.8-py3-none-any.whl")[:16]}…` |',
     f'| GeoNames (villes > 1 000 hab.) | paquet npm cities.json 1.1.66 | https://www.npmjs.com/package/cities.json | CC BY 4.0 (GeoNames) | Coordonnées de lieux de thé (source G01) | `{sh("data/raw/geonames/cities.json-1.1.66.tgz")[:16]}…` |',
     '| Coordonnées d’articles Wikipédia (infobox / GeoHack) | consultées le 2026-11-30 | https://fr.wikipedia.org, https://en.wikipedia.org | CC BY-SA 4.0 (texte) ; les coordonnées sont des faits cités avec l’URL de l’article | Coordonnées de lieux de thé (source G02) | — |',
     '', '## Logiciels, polices et bibliothèques', '',
     '| Élément | Version | Licence |', '|---|---|---|',
     '| MapLibre GL JS (auto-hébergé) | 5.24.0 | BSD-3-Clause |', '| Playwright (tests) | 1.63.0 | Apache-2.0 |',
     '| Source Sans 3 (paquet npm source-sans 3.52.0) / Source Serif 4 (source-serif 4.5.1) | voir styles/fonts | SIL Open Font License 1.1 |',
     '| Python : geopandas, shapely, pyproj, rasterio, matplotlib, numpy, scipy, Pillow, coloraide | voir requirements.txt | BSD / MIT / PSF |', '',
     '## Sources documentaires des 51 entrées', '',
     f'{len(A["sources"])} sources. Les sources marquées « indice (commercial) » ne fondent jamais seules une affirmation. Les citations (≤ 25 mots) sont dans `data/tea/claims.csv`.', '',
     '| Id | Source | Auteur / organisme | Année | Type | Fiabilité | Accès | URL |', '|---|---|---|---|---|---|---|---|']
for s in A['sources']:
    R.append(f'| {s["source_id"]} | {md(s["title"])} | {md(s["author_org"])} | {md(s["year"])} | {md(s["source_type"])} | {md(s["reliability"])} | {md(s["access_status"])} ({md(s["accessed"])}) | {md(s["url"])} |')
R += ['', '## Licences du projet', '', '- Code (scripts, site) : MIT (`LICENSE`).', '- Base de données des thés (`data/tea/`) et textes de l’atlas : CC BY 4.0 (`LICENSE-DATA.md`), sous réserve des licences des sources tierces ci-dessus.',
      '- Données dérivées redistribuées (`web/public/data/`, `data/processed/*.geojson`) : héritent des licences de leurs sources (Natural Earth domaine public ; Copernicus avec mention ; GeoNames CC BY 4.0 ; grille Köppen : vérifier avant republication).']
open(os.path.join(REPORTS, 'sources_licences.md'), 'w').write('\n'.join(R) + '\n')

# ------------------------------------------------------------------ rapport SIG
V = json.load(open(os.path.join(PROC, 'vectors_report.json'))); RA = json.load(open(os.path.join(PROC, 'rasters_report.json')))
WD = json.load(open(os.path.join(REPORTS, 'web_data.json'))) if os.path.exists(os.path.join(REPORTS, 'web_data.json')) else {}
g = CHK['gis']; ok = sum(1 for x in g if x['match'])
Gm = ['# Rapport SIG', '', f'Édition du {today}.', '',
      '## Référentiels', '', '- Stockage : EPSG:4326 (WGS 84) pour toutes les données vectorielles et la base des lieux.',
      f'- Planche PDF : conique équivalente d’Albers `{ALBERS}` (parallèles 25° N et 47° N, méridien 105° E). Grille raster : 1 km, emprise {RA["albers"]["bounds"]}.',
      '- Site web : Web Mercator (EPSG:3857) pour les rasters superposés (relief, Köppen) ; vecteurs servis en EPSG:4326.', '',
      '## Couches vectorielles (Natural Earth 1:10m, découpe 64–146° E, 4–58° N)', '', '| Couche | Entités | Géométries invalides corrigées | Note |', '|---|---:|---:|---|']
for k, v in V['layers'].items():
    Gm.append(f'| {k} | {v.get("features")} | {v.get("invalid_before_fix", 0)} | {md(v.get("note", ""))} |')
Gm += ['', '## Rasters', '', f'- MNE Copernicus GLO-90 : 3 112 tuiles, mosaïque 0,01° de {RA["dem"]["shape"][1]} × {RA["dem"]["shape"][0]} px ; altitude min {RA["dem"]["min"]:.0f} m, max {RA["dem"]["max"]:.0f} m ; part de mer (NaN) {RA["dem"]["nan_fraction"]:.1%}.',
       f'- Köppen–Geiger : {RA["koppen"]["shape"][1]} × {RA["koppen"]["shape"][0]} px à {RA["koppen"]["res_deg"]:.4f}° ; {len(RA["koppen"]["classes_present"]) - 1} classes présentes dans l’emprise.',
       '- Limite des climats C : contour 0,5 du masque « classe C » lissé (gaussien σ = 1,2 px sur la grille Albers 4 km), restreint à 104–122° E et 31,5–35,8° N, tronçons < 100 km écartés. Elle sert de repère à la transition Qinling–Huaihe ; ce n’est pas une ligne officielle. Exportée dans `data/processed/koppen_c_limit.geojson` et utilisée telle quelle par le site.',
       '- Les trois grands étages topographiques ne sont pas tracés : aucune géométrie de référence n’a été trouvée ; ils se lisent dans les teintes hypsométriques.', '',
       '## Contrôle des lieux de thé', '', f'- {len(g)} lieux ponctuels contrôlés ; point situé dans la province attendue (Natural Earth admin-1) : **{ok} / {len(g)}**.',
       f'- Erreurs d’intégrité de la base : {len(CHK["errors"])} ; avertissements : {len(CHK["warnings"])}.', '',
       '| Lieu | Province attendue | Province (NE) | Concordance | Altitude MNE 1 km (m) | Köppen |', '|---|---|---|---|---:|---|']
for x in g:
    Gm.append(f'| {x["place_id"]} {md(P[x["place_id"]]["name_fr"])} | {x["expected"]} | {x["province_ne"]} | {"oui" if x["match"] else "NON"} | {x["dem_1km_m"]} | {x["koppen"]} |')
Gm += ['', 'L’altitude est celle de la cellule de 1 km contenant le point représentatif ; elle ne décrit pas l’altitude des jardins de thé.', '',
       '## Données web exportées', '', '| Fichier | Entités | Octets |', '|---|---:|---:|']
for k, v in WD.items():
    Gm.append(f'| {k} | {v.get("features", "")} | {v["bytes"]} |')
open(os.path.join(REPORTS, 'gis_report.md'), 'w').write('\n'.join(Gm) + '\n')
print('rapports écrits : tea_audit.md, sources_licences.md, gis_report.md')
