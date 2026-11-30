"""Sélection des villes (Natural Earth populated places) selon des critères explicites."""
import os, sys, json
import geopandas as gpd, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from common import *
p = gpd.read_file(os.path.join(PROC, 'ne_places.geojson'))
CN = ['CHN', 'TWN', 'HKG', 'MAC']
NEIGH = ['MNG', 'RUS', 'KAZ', 'KGZ', 'TJK', 'AFG', 'PAK', 'IND', 'NPL', 'BTN', 'MMR', 'LAO', 'VNM', 'PRK', 'KOR', 'BGD', 'THA', 'JPN', 'PHL', 'KHM']
# Anomalies Natural Earth : villes codées « Admin-1 capital » qui ne sont pas des capitales provinciales
NE_NOT_CAPITAL = {'Fushun', 'Zhaotang'}  # Zhaotang = graphie NE de Zhaotong
HIST = {'Luoyang', 'Kaifeng', 'Datong', 'Dunhuang', 'Kashgar', 'Lijiang', 'Guilin', 'Xiamen'}
rows = []
for _, r in p.iterrows():
    cat = None
    if r.adm0_a3 in CN:
        if r.featurecla in ('Admin-0 capital', 'Admin-0 region capital'): cat = 'capitale'
        elif r.featurecla == 'Admin-1 capital' and r.adm0_a3 == 'CHN' and r['name'].strip() not in NE_NOT_CAPITAL: cat = 'capitale provinciale'
        elif r.featurecla == 'Admin-1 capital' and r['name'] in ('Kaohsiung', 'Taichung', 'Tainan'): cat = 'métropole' if (r.pop_max or 0) >= 5_000_000 else 'ville principale (Taïwan)'
        elif (r.pop_max or 0) >= 5_000_000: cat = 'métropole'
        elif r['name'] in HIST: cat = 'ville historique / touristique'
        elif r['name'] == 'Suzhou' and r.geometry.x > 120: cat = 'ville historique / touristique'
        elif r['name'] == 'Dali' and r.scalerank == 6: cat = 'ville historique / touristique'
    elif r.adm0_a3 in NEIGH and r.featurecla == 'Admin-0 capital':
        cat = 'capitale étrangère'
    if cat:
        rows.append(dict(city_id='C' + str(int(r.ne_id)), name=r['name'], name_fr=r.name_fr or r['name'], name_zh=r.name_zh, country=r.adm0_a3,
                         category=cat, pop_max=int(r.pop_max or 0), metropole=bool((r.pop_max or 0) >= 5_000_000), scalerank=int(r.scalerank),
                         wikidata=r.wikidataid, geometry=r.geometry))
g = gpd.GeoDataFrame(rows, crs=4326)
# corrections d’exonymes français usuels
FIX = {'Beijing': 'Pékin', 'Nanjing': 'Nankin', 'Guangzhou': 'Canton', 'Xi\'an': 'Xi’an', 'Lhasa': 'Lhassa', 'Hong Kong': 'Hong Kong', 'Macau': 'Macao', 'Kashgar': 'Kachgar'}
g['name_fr'] = [FIX.get(n, f) for n, f in zip(g.name, g.name_fr)]
g.to_file(os.path.join(PROC, 'cities.geojson'), driver='GeoJSON')
print(g.category.value_counts().to_dict()); print(sorted(g[g.country.isin(CN)].name_fr.tolist()))
