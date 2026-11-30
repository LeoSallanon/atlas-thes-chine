"""Exporte les données du site web (web/public/) à partir de la base canonique et des couches traitées.

Sorties (toutes en EPSG:4326 pour les vecteurs ; rasters en EPSG:3857 superposés par MapLibre) :
  web/public/data/atlas.json            base canonique (copie de data/processed/atlas.json)
  web/public/data/tea_places.geojson    une entité par couple thé × lieu ponctuel
  web/public/data/*.geojson             fond vectoriel simplifié (Natural Earth 10m)
  web/public/data/relief.jpg            teintes hypsométriques + estompage (Copernicus GLO-90), Web Mercator
  web/public/data/koppen.png            classes Köppen–Geiger regroupées (Rubel et al. 100″), Web Mercator
  web/public/data/layers.json           emprises et métadonnées des rasters
  web/public/atlas-thes-chine-A3.pdf    planche imprimable (copie de dist/)
"""
import os, sys, json, shutil
import numpy as np
import geopandas as gpd
import rasterio.features
from rasterio.transform import from_bounds
from shapely.ops import unary_union
from PIL import Image
from matplotlib.colors import to_rgb
sys.path.insert(0, os.path.dirname(__file__))
from common import *

OUT = os.path.join(WEB, 'public', 'data')
os.makedirs(OUT, exist_ok=True)
G = json.load(open(os.path.join(PROC, 'merc_grid.json')))
TOK = json.load(open(os.path.join(ROOT, 'styles', 'tokens.json')))
UI = TOK['ui']
MB = G['merc_bounds']; LL = G['lonlat_bounds']
rep = {}

def L(n): return gpd.read_file(os.path.join(PROC, n + '.geojson'))
def save(gdf, name, tol=None, cols=None):
    g = gdf.copy()
    if cols is not None: g = g[cols + ['geometry']]
    if tol: g['geometry'] = g.geometry.simplify(tol, preserve_topology=True)
    g = g[~g.geometry.is_empty]
    p = os.path.join(OUT, name + '.geojson')
    if os.path.exists(p): os.remove(p)
    g.to_file(p, driver='GeoJSON', COORDINATE_PRECISION=4)
    rep[name] = {'features': int(len(g)), 'bytes': os.path.getsize(p)}

# ------------------------------------------------------------------ vecteurs
bl = L('boundaries_land'); save(bl[bl.featurecla != 'Overlay limit'], 'boundaries_land', 0.01, ['featurecla', 'name'])
save(L('boundaries_disputed'), 'boundaries_disputed', 0.01, ['featurecla', 'name'])
HATCH_EXCLUDE = {'Taiwan', 'North Borneo', 'Junagadh and Manavadar', 'Korean Demilitarized Zone (south)', 'Korean Demilitarized Zone (north)', 'Korean islands under UN jurisdiction', 'Kuril Is.', 'Dokdo'}
da = L('disputed_areas'); save(da[~da.brk_name.isin(HATCH_EXCLUDE)], 'disputed_areas', 0.01, ['brk_name'])
save(L('province_lines'), 'province_lines', 0.01, [])
rv = L('rivers'); rv = rv[rv.scalerank <= 7]
save(rv, 'rivers', 0.01, [c for c in ('name', 'name_fr', 'scalerank') if c in rv.columns])
lk = L('lakes'); save(lk[lk.scalerank <= 7], 'lakes', 0.01, [c for c in ('name', 'scalerank') if c in lk.columns])
save(L('coastline'), 'coastline', 0.01, [])
ct = L('cities'); save(ct, 'cities', None, [c for c in ('name_fr', 'name', 'category', 'pop_max') if c in ct.columns])
pv = L('provinces')
lab = pv[~pv['iso_3166_2'].isin(['HKG', 'MAC', 'CN-X01~', 'CN-BJ', 'CN-TJ', 'CN-SH'])].copy()  # RAS et municipalités : nom porté par la ville ; Paracels : hors carte
lab['geometry'] = lab.geometry.representative_point()
FR = {'CN-XZ': 'Tibet (Xizang)', 'CN-NM': 'Mongolie-Intérieure', 'CN-BJ': 'Pékin', 'CN-NX': 'Ningxia', 'CN-SN': 'Shaanxi', 'CN-HI': 'Hainan'}
lab['label'] = [FR.get(c, (n or m)) for c, n, m in zip(lab['iso_3166_2'], lab.get('name_fr', lab['name']), lab['name'])]
save(lab, 'province_labels', None, ['label', 'iso_3166_2'])
for n in ('tea_places', 'places', 'koppen_c_limit'):
    shutil.copy(os.path.join(PROC, n + '.geojson'), os.path.join(OUT, n + '.geojson'))
    rep[n] = {'bytes': os.path.getsize(os.path.join(OUT, n + '.geojson'))}
shutil.copy(os.path.join(PROC, 'atlas.json'), os.path.join(OUT, 'atlas.json'))

# ------------------------------------------------------------------ rasters Web Mercator
dem = np.load(os.path.join(PROC, 'dem_merc.npy')).astype(np.float32)
H, W = dem.shape
tr = from_bounds(*MB, W, H)
ys = MB[3] - (np.arange(H) + 0.5) * (MB[3] - MB[1]) / H
lat = np.degrees(2 * np.arctan(np.exp(ys / 6378137.0)) - np.pi / 2)
px = (MB[2] - MB[0]) / W                     # m Mercator / pixel
d = np.where(np.isnan(dem), 0, dem)
gy, gx = np.gradient(d)
k = (px * np.cos(np.radians(lat)))[:, None]  # taille réelle au sol du pixel
gx = gx / k; gy = -gy / k
slope = np.arctan(1.6 * np.hypot(gx, gy))   # légère exagération verticale (1,6) pour la lisibilité écran
aspect = np.arctan2(gy, -gx)
hs = np.zeros_like(d)
for az, w in ((315, 0.5), (270, 0.2), (0, 0.2), (225, 0.1)):
    a = np.radians(360 - az + 90); z = np.radians(45)
    hs += w * np.clip(np.cos(z) * np.cos(slope) + np.sin(z) * np.sin(slope) * np.cos(a - aspect), 0, 1)
HYPSO = [(-500, '#EEF0E3'), (200, '#E8E6D0'), (500, '#E0DAC0'), (1000, '#D5C9A8'), (2000, '#C8B796'), (3000, '#BDAA8D'), (4000, '#B4A58F'), (5000, '#CFCAC2')]
rgb = np.zeros((H, W, 3), np.float32)
for i, (th, c) in enumerate(HYPSO):
    hi = HYPSO[i + 1][0] if i + 1 < len(HYPSO) else 1e9
    rgb[(d >= th) & (d < hi)] = to_rgb(c)
shade = 0.62 + 0.38 * hs[..., None]; flat = 0.62 + 0.38 * np.cos(np.radians(45))
rgb = np.clip(rgb * shade / flat, 0, 1)
ctry = L('countries').to_crs(3857); land = L('land').to_crs(3857); isl = L('minor_islands').to_crs(3857)
china = unary_union(ctry[ctry.adm0_a3.isin(['CHN', 'TWN', 'HKG', 'MAC'])].geometry)
cm = rasterio.features.rasterize([(china, 1)], out_shape=(H, W), transform=tr, fill=0).astype(bool)
lm = rasterio.features.rasterize([(g, 1) for g in list(land.geometry) + list(isl.geometry)], out_shape=(H, W), transform=tr, fill=0).astype(bool)
rgb_out = rgb * 0.45 + np.array(to_rgb(UI['land_out'])) * 0.55
img = np.where(cm[..., None], rgb, rgb_out)
img = np.where(lm[..., None], img, np.array(to_rgb(UI['sea'])))
Image.fromarray((img * 255).astype(np.uint8)).save(os.path.join(OUT, 'relief.jpg'), quality=86, optimize=True, progressive=True)

KC = json.load(open(os.path.join(PROC, 'koppen_codes.json'))); inv = {v: int(k) for k, v in KC.items()}
KG_GROUPS = [('Tropical (A)', ['Af', 'Am', 'As', 'Aw'], '#B9D8B0'), ('Subtropical humide (Cfa)', ['Cfa'], '#9FC38F'), ('Subtropical à hiver sec (Cwa)', ['Cwa'], '#CCDB97'),
             ('Tempéré d’altitude (Cwb, Cfb…)', ['Cwb', 'Cwc', 'Cfb', 'Cfc', 'Csa', 'Csb', 'Csc'], '#8CB5A8'), ('Continental à hiver sec (Dwa/b…)', ['Dwa', 'Dwb', 'Dfa', 'Dsa', 'Dsb'], '#AFBBDB'),
             ('Continental froid (Dwc, Dfb, Dfc…)', ['Dwc', 'Dwd', 'Dfb', 'Dfc', 'Dfd', 'Dsc', 'Dsd'], '#8D99C4'), ('Steppe (BS)', ['BSh', 'BSk'], '#E6CD95'), ('Désert (BW)', ['BWh', 'BWk'], '#F1E0B2'),
             ('Toundra / glace (ET, EF)', ['ET', 'EF'], '#D2D3DD')]
kg = np.load(os.path.join(PROC, 'koppen_merc.npy'))
kimg = np.zeros(kg.shape + (4,), np.uint8)
for _, codes, c in KG_GROUPS:
    m = np.isin(kg, [inv[x] for x in codes if x in inv]); kimg[m, :3] = (np.array(to_rgb(c)) * 255).astype(np.uint8); kimg[m, 3] = 255
Image.fromarray(kimg, 'RGBA').save(os.path.join(OUT, 'koppen.png'), optimize=True)

coords = [[LL[0], LL[3]], [LL[2], LL[3]], [LL[2], LL[1]], [LL[0], LL[1]]]
json.dump({'bounds_lonlat': LL, 'image_coordinates': coords,
           'relief': {'source': 'Copernicus DEM GLO-90 (agrégé à 0,01° puis Web Mercator)', 'classes_m': [h[0] for h in HYPSO], 'colors': [h[1] for h in HYPSO]},
           'koppen': {'source': 'Köppen–Geiger, Rubel et al., grille 100″ (via kgcpy)', 'groups': [{'label': a, 'codes': b, 'color': c} for a, b, c in KG_GROUPS]}},
          open(os.path.join(OUT, 'layers.json'), 'w'), ensure_ascii=False, indent=1)
for n in ('relief.jpg', 'koppen.png'): rep[n] = {'bytes': os.path.getsize(os.path.join(OUT, n))}

# ------------------------------------------------------------------ PDF et polices
pub = os.path.join(WEB, 'public')
shutil.copy(os.path.join(DIST, 'atlas-thes-chine-A3.pdf'), os.path.join(pub, 'atlas-thes-chine-A3.pdf'))
shutil.copy(os.path.join(DIST, 'atlas-thes-chine-A3-apercu.png'), os.path.join(pub, 'apercu.png'))
fd = os.path.join(pub, 'fonts'); os.makedirs(fd, exist_ok=True)
for f in ('SourceSans3-Regular.ttf.woff2', 'SourceSans3-Semibold.ttf.woff2', 'SourceSans3-It.ttf.woff2', 'SourceSerif4-Semibold.ttf.woff2', 'LICENSE-SourceSans3.md', 'LICENSE-SourceSerif4.md'):
    shutil.copy(os.path.join(ROOT, 'styles', 'fonts', f), os.path.join(fd, f))
json.dump(rep, open(os.path.join(REPORTS, 'web_data.json'), 'w'), indent=1)
print(json.dumps(rep, indent=1))
