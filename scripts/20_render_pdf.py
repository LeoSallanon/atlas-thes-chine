"""Rendu de la planche A3 paysage (PDF vectoriel + SVG + PNG 300 dpi) depuis data/processed/atlas.json.
Toutes les géométries proviennent des couches préparées (Natural Earth, Copernicus DEM, Köppen–Geiger) ;
aucun contour n'est dessiné à la main. Les positions de badges sont des déports graphiques reliés au point réel."""
import os, sys, json, math, datetime
import numpy as np, geopandas as gpd, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, PathPatch, Polygon as MPoly
from matplotlib.lines import Line2D
from matplotlib.colors import to_rgb
import matplotlib.patheffects as pe
from shapely.geometry import box, Point, LineString
from shapely.ops import unary_union
from pyproj import Transformer
import rasterio.features
from rasterio.transform import from_bounds
sys.path.insert(0, os.path.dirname(__file__))
from common import *

# ------------------------------------------------------------------ polices
FD = os.path.join(ROOT, 'styles', 'fonts')
for f in os.listdir(FD):
    if f.endswith('.ttf'): fm.fontManager.addfont(os.path.join(FD, f))
fm.fontManager.addfont('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc')
SANS, SERIF = 'Source Sans 3', 'Source Serif 4'
plt.rcParams.update({'pdf.fonttype': 42, 'svg.fonttype': 'none', 'font.family': SANS, 'axes.linewidth': 0})

A = json.load(open(os.path.join(PROC, 'atlas.json')))
TOK = A['tokens']; UI = TOK['ui']; FAM = TOK['families']
TEAS = {t['tea_id']: t for t in A['teas']}; PLACES = {p['place_id']: p for p in A['places']}
SRC = {s['source_id']: s for s in A['sources']}
TR = Transformer.from_crs(4326, ALBERS, always_xy=True)
def P(lon, lat): return TR.transform(lon, lat)
def col(fam, cls): return FAM[fam]['ramp'][cls - 1]

# ------------------------------------------------------------------ page & mise en page (mm)
PW, PH = 420.0, 297.0
fig = plt.figure(figsize=(PW / 25.4, PH / 25.4), dpi=300)
fig.patch.set_facecolor(UI['paper'])
def axmm(x, y, w, h, z=1):
    ax = fig.add_axes([x / PW, 1 - (y + h) / PH, w / PW, h / PH], zorder=z)
    ax.set_axis_off(); return ax
PAGE = axmm(0, 0, PW, PH, z=50); PAGE.set_xlim(0, PW); PAGE.set_ylim(PH, 0); PAGE.patch.set_alpha(0)
def pt2mm(p): return p * 25.4 / 72
MIN_PT = 7.0  # plancher typographique du brief (annotations) : appliqué à tout texte de la planche
def text(x, y, s, size=8, w='normal', c=None, ha='left', va='baseline', fam=SANS, style='normal', z=60, **k):
    size = max(size, MIN_PT)
    return PAGE.text(x, y, s, fontsize=size, fontweight=w, color=c or UI['ink'], ha=ha, va=va, family=fam, style=style, zorder=z, **k)

GRID = json.load(open(os.path.join(PROC, 'albers_grid.json')))
MAIN = dict(x=10, y=27, w=240, h=192, bounds=tuple(GRID['bounds']))
INSET = dict(x=255, y=27, w=100)
# emprise de l'encart A (Chine orientale et Taïwan)
lo = np.r_[np.linspace(115.4, 122.3, 40), np.full(40, 122.3), np.linspace(122.3, 115.4, 40), np.full(40, 115.4)]
la = np.r_[np.full(40, 22.85), np.linspace(22.85, 32.2, 40), np.full(40, 32.2), np.linspace(32.2, 22.85, 40)]
ix, iy = P(lo, la)
IB = (ix.min(), iy.min(), ix.max(), iy.max())
INSET['h'] = INSET['w'] * (IB[3] - IB[1]) / (IB[2] - IB[0])
INSET['bounds'] = IB

# ------------------------------------------------------------------ données vectorielles (projetées)
def L(n): return gpd.read_file(os.path.join(PROC, n + '.geojson'))
clipW = box(60, 0, 150, 60)
countries = L('countries').to_crs(ALBERS)
provinces = L('provinces').to_crs(ALBERS)
plines = L('province_lines').to_crs(ALBERS)
bland = L('boundaries_land').to_crs(ALBERS)
bland = bland[bland.featurecla != 'Overlay limit']  # bords de la DMZ coréenne (limites de superposition, pas des frontières)
bdisp = L('boundaries_disputed').to_crs(ALBERS)
darea = L('disputed_areas')
HATCH_EXCLUDE = {'Taiwan', 'North Borneo', 'Junagadh and Manavadar', 'Korean Demilitarized Zone (south)', 'Korean Demilitarized Zone (north)', 'Korean islands under UN jurisdiction', 'Kuril Is.', 'Dokdo'}
darea = darea[~darea.brk_name.isin(HATCH_EXCLUDE)].to_crs(ALBERS)
coast = L('coastline').to_crs(ALBERS)
land = L('land').to_crs(ALBERS)
islands = L('minor_islands').to_crs(ALBERS)
lakes = L('lakes'); lakes = lakes[lakes.scalerank <= 7].to_crs(ALBERS)
rivers = L('rivers').to_crs(ALBERS)
physreg = L('regions_physical').to_crs(ALBERS)
marine = L('marine').to_crs(ALBERS)
cities = L('cities').to_crs(ALBERS)

# ------------------------------------------------------------------ fond raster (relief + teintes hypsométriques)
dem = np.load(os.path.join(PROC, 'dem_albers_1km.npy'))
hs = np.load(os.path.join(PROC, 'hillshade_albers_1km.npy'))
B = GRID['bounds']; H, W = dem.shape
tr = from_bounds(*B, W, H)
china_geom = unary_union(countries[countries.adm0_a3.isin(['CHN', 'TWN', 'HKG', 'MAC'])].geometry)
cmask = rasterio.features.rasterize([(china_geom, 1)], out_shape=(H, W), transform=tr, fill=0).astype(bool)
landmask = rasterio.features.rasterize([(g, 1) for g in land.geometry] + [(g, 1) for g in islands.geometry], out_shape=(H, W), transform=tr, fill=0).astype(bool)
HYPSO = [(-500, '#EEF0E3'), (200, '#E8E6D0'), (500, '#E0DAC0'), (1000, '#D5C9A8'), (2000, '#C8B796'), (3000, '#BDAA8D'), (4000, '#B4A58F'), (5000, '#CFCAC2')]
HYPSO_LBL = ['0–200 m', '200–500', '500–1 000', '1 000–2 000', '2 000–3 000', '3 000–4 000', '4 000–5 000', '> 5 000 m']
def hypso_rgb(d):
    out = np.zeros(d.shape + (3,), np.float32)
    for i, (th, c) in enumerate(HYPSO):
        hi = HYPSO[i + 1][0] if i + 1 < len(HYPSO) else 1e9
        m = (d >= th) & (d < hi)
        out[m] = to_rgb(c)
    return out
dd = np.where(np.isnan(dem), 0, dem)
rgb = hypso_rgb(dd)
shade = 0.62 + 0.38 * hs[..., None]          # estompage multiplicatif discret
flat = 0.62 + 0.38 * np.sin(np.radians(40))   # valeur sur terrain plat -> normalisation
rgb = np.clip(rgb * shade / flat, 0, 1)
paper = np.array(to_rgb(UI['land_out']))
out_fac = 0.55
rgb_out = rgb * (1 - out_fac) + paper * out_fac   # pays voisins : fond adouci
img = np.where(cmask[..., None], rgb, rgb_out)
alpha = (landmask | ~np.isnan(dem)) & landmask
rgba = np.dstack([img, alpha.astype(np.float32)])

# ------------------------------------------------------------------ Köppen -> limite C / (B, D) dérivée
kg = np.load(os.path.join(PROC, 'koppen_albers_4km.npy'))
KC = json.load(open(os.path.join(PROC, 'koppen_codes.json')))

def draw_map(ax, bounds, scale_mm_per_m, detail='main'):
    x0, y0, x1, y1 = bounds
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal')
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc=UI['sea'], ec='none', zorder=0))
    ax.imshow(rgba, extent=(B[0], B[2], B[1], B[3]), origin='upper', interpolation='bilinear' if detail == 'main' else 'bicubic', zorder=1)
    win = box(x0, y0, x1, y1)
    lw = lambda pt: pt  # largeurs en points
    lakes.clip(win).plot(ax=ax, fc=UI['sea'], ec='#9BB3BF', lw=0.25, zorder=3)
    rv = rivers.clip(win)
    rv[rv.scalerank <= (6 if detail == 'main' else 8)].plot(ax=ax, color=UI['river'], lw=0.45 if detail == 'main' else 0.55, zorder=3)
    rv[rv.scalerank <= 2].plot(ax=ax, color=UI['river'], lw=0.8, zorder=3)
    # zones contestées (hachures)
    for g in darea.clip(win).geometry:
        for poly in getattr(g, 'geoms', [g]):
            if poly.geom_type != 'Polygon': continue
            ax.add_patch(MPoly(np.asarray(poly.exterior.coords)[:, :2], closed=True, fc='none', ec=UI['disputed'], hatch='/////', lw=0, zorder=4, alpha=0.55))
    provinces.boundary.clip(win).plot(ax=ax, color=UI['province'], lw=0.35 if detail == 'main' else 0.5, zorder=5)
    coast.clip(win).plot(ax=ax, color='#6F8C99', lw=0.3, zorder=5)
    bl = bland.clip(win)
    bl.plot(ax=ax, color='#FFFFFF', lw=1.9, zorder=6, alpha=0.8)
    bl.plot(ax=ax, color=UI['border'], lw=0.8, zorder=6)
    bd = bdisp.clip(win)
    bd.plot(ax=ax, color=UI['disputed'], lw=0.8, linestyle=(0, (3, 2)), zorder=6)
    # limite Köppen C / non-C dérivée (Chine orientale uniquement, repère Qinling–Huaihe)
    if detail == 'main':
        isC = np.isin(kg, [int(k) for k, v in KC.items() if v.startswith('C')]).astype(float)
        kh, kw = kg.shape
        xs = np.linspace(B[0], B[2], kw); ys = np.linspace(B[3], B[1], kh)
        from scipy.ndimage import gaussian_filter
        sm = gaussian_filter(isC, 1.2)
        cs = ax.contour(xs, ys, sm, levels=[0.5], colors='none')
        segs = []
        for path in cs.get_paths():
            for poly in path.to_polygons(closed_only=False):
                ls = LineString(poly)
                segs.append(ls)
        cs.remove()
        # fenêtre : 104–122 °E, 31,5–36 °N
        wx, wy = P(np.array([104, 122, 122, 104]), np.array([31.5, 31.5, 35.8, 35.8]))
        win_q = MPoly(np.c_[wx, wy]).get_path()
        from shapely.geometry import Polygon as SPoly
        wq = SPoly(np.c_[wx, wy])
        kept = [s.intersection(wq) for s in segs if s.length > 150000 and s.intersects(wq)]
        for s in kept:
            for part in getattr(s, 'geoms', [s]):
                if part.length < 100000: continue
                xy = np.asarray(part.coords)
                ax.plot(xy[:, 0], xy[:, 1], color=UI['accent'], lw=1.1, ls=(0, (6, 2, 1, 2)), zorder=7, alpha=0.9)
        A['_kq'] = [np.asarray(p.coords).tolist() for s in kept for p in getattr(s, 'geoms', [s]) if p.length >= 100000]
        # export de la ligne dérivée (EPSG:4326) pour le site web : une seule géométrie pour les deux supports
        TRi = Transformer.from_crs(ALBERS, 4326, always_xy=True)
        feats = []
        for xy in A['_kq']:
            xy = np.asarray(xy); lo_, la_ = TRi.transform(xy[:, 0], xy[:, 1])
            feats.append({'type': 'Feature', 'properties': {'name': 'Limite climats C (Köppen–Geiger, dérivée)', 'method': 'contour 0.5 du masque C lissé (gaussien σ=1.2 px, grille 4 km Albers), fenêtre 104–122°E 31.5–35.8°N', 'source': 'Rubel et al. 100″'},
                          'geometry': {'type': 'LineString', 'coordinates': [[round(a, 4), round(b, 4)] for a, b in zip(lo_, la_)]}})
        json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(PROC, 'koppen_c_limit.geojson'), 'w'))

ax = axmm(MAIN['x'], MAIN['y'], MAIN['w'], MAIN['h'], z=2)
draw_map(ax, MAIN['bounds'], None, 'main')
axi = axmm(INSET['x'], INSET['y'], INSET['w'], INSET['h'], z=3)
draw_map(axi, INSET['bounds'], None, 'inset')
for a, m in ((ax, MAIN), (axi, INSET)):
    PAGE.add_patch(Rectangle((m['x'], m['y']), m['w'], m['h'], fc='none', ec=UI['ink'], lw=0.6, zorder=55))

def to_page(a, x, y):
    """coordonnées carte (Albers) -> mm page"""
    px, py = a.transData.transform((x, y))
    fx, fy = fig.transFigure.inverted().transform((px, py))
    return fx * PW, (1 - fy) * PH
def inside(m, X, Y, pad=1.5):
    return m['x'] + pad <= X <= m['x'] + m['w'] - pad and m['y'] + pad <= Y <= m['y'] + m['h'] - pad

# ------------------------------------------------------------------ graticule
def graticule(a, m, step=10, lons=range(60, 151, 10), lats=range(10, 61, 10), labels=True):
    for lon in lons:
        la_ = np.linspace(0, 60, 200); x, y = P(np.full_like(la_, lon), la_)
        a.plot(x, y, color='#8A9AA3', lw=0.25, alpha=0.6, zorder=2.5)
    for lat in lats:
        lo_ = np.linspace(55, 155, 300); x, y = P(lo_, np.full_like(lo_, lat))
        a.plot(x, y, color='#8A9AA3', lw=0.25, alpha=0.6, zorder=2.5)
    if not labels: return
    x0, y0, x1, y1 = m['bounds']
    for lon in lons:   # étiquettes en bas
        la_ = np.linspace(0, 60, 2000); x, y = P(np.full_like(la_, lon), la_)
        k = np.argmin(np.abs(y - y0))
        if x0 < x[k] < x1 and abs(y[k] - y0) < 50000:
            X, Y = to_page(a, x[k], y0); text(X, Y + 3.2, f'{lon}° E', 6.5, c=UI['ink_soft'], ha='center')
    for lat in lats:   # étiquettes à gauche
        lo_ = np.linspace(55, 155, 4000); x, y = P(lo_, np.full_like(lo_, lat))
        k = np.argmin(np.abs(x - x0))
        if y0 < y[k] < y1 and abs(x[k] - x0) < 50000:
            X, Y = to_page(a, x0, y[k]); text(X - 1.2, Y + 0.8, f'{lat}° N', 6.5, c=UI['ink_soft'], ha='right')
graticule(ax, MAIN)
graticule(axi, INSET, lons=range(116, 123, 2), lats=range(24, 33, 2), labels=False)
# étiquettes graticule encart (bord droit / bas)
for lat in range(24, 33, 2):
    lo_ = np.linspace(110, 130, 3000); x, y = P(lo_, np.full_like(lo_, lat)); k = np.argmin(np.abs(x - INSET['bounds'][2]))
    if INSET['bounds'][1] < y[k] < INSET['bounds'][3]:
        X, Y = to_page(axi, INSET['bounds'][2], y[k]); text(X + 0.8, Y + 0.8, f'{lat}°N', 5.8, c=UI['ink_soft'])
for lon in range(116, 123, 2):
    la_ = np.linspace(15, 40, 3000); x, y = P(np.full_like(la_, lon), la_); k = np.argmin(np.abs(y - INSET['bounds'][1]))
    if INSET['bounds'][0] < x[k] < INSET['bounds'][2]:
        X, Y = to_page(axi, x[k], INSET['bounds'][1]); text(X, Y + 2.8, f'{lon}°E', 5.8, c=UI['ink_soft'], ha='center')

# ------------------------------------------------------------------ cadre de l'encart sur la carte principale
fx, fy = P(lo, la)
ax.plot(fx, fy, color=UI['ink'], lw=0.7, zorder=8)
X, Y = to_page(ax, fx[lo.size * 3 // 4 - 1], IB[3])
X, Y = to_page(ax, *P(115.5, 32.35))
text(X, Y - 0.8, 'Encart A', 6.8, 'semibold', c=UI['ink'])

halo = [pe.withStroke(linewidth=1.6, foreground=UI['paper'], alpha=0.85)]
halo_sea = [pe.withStroke(linewidth=1.4, foreground=UI['sea'], alpha=0.8)]

# ------------------------------------------------------------------ toponymes : pays, mers, régions physiques, provinces
CTRY_LBL = {'MNG': ('MONGOLIE', 103, 46.3), 'RUS': ('RUSSIE', 124, 53.5), 'KAZ': ('KAZAKHSTAN', 76, 47.5), 'KGZ': ('KIRGHIZISTAN', 74.8, 41.6),
            'TJK': ('TADJIKISTAN', 71.2, 38.6), 'AFG': ('AFGH.', 68.5, 35.8), 'PAK': ('PAKISTAN', 70.5, 31.5), 'IND': ('INDE', 79.5, 25.5), 'NPL': ('NÉPAL', 84.2, 28.2),
            'BTN': ('BHOUTAN', 90.9, 27.1), 'MMR': ('BIRMANIE', 96.2, 21.8), 'LAO': ('LAOS', 102.6, 19.8), 'VNM': ('VIÊT NAM', 105.6, 21.1), 'PRK': ('CORÉE\nDU NORD', 127.0, 40.3),
            'KOR': ('CORÉE\nDU SUD', 128.0, 36.4), 'JPN': ('JAPON', 133.5, 34.8), 'BGD': ('BANGL.', 90.2, 23.9), 'THA': ('THAÏLANDE', 100.5, 18.6), 'PHL': ('PHILIPPINES', 121.4, 17.9)}
for k, (s, lon, lat) in CTRY_LBL.items():
    X, Y = to_page(ax, *P(lon, lat))
    if inside(MAIN, X, Y, 3): text(X, Y, s, 7.2, 'semibold', c='#7D7468', ha='center', va='center', path_effects=halo, linespacing=0.95)
X, Y = to_page(ax, *P(96.5, 36.2)); text(X, Y, 'C  H  I  N  E', 15, 'semibold', c='#6B5F52', ha='center', va='center', fam=SERIF, path_effects=halo)
SEA = [('Mer Jaune', 123.9, 36.1), ('Mer de Chine\norientale', 125.6, 29.0), ('Mer de Chine\nméridionale', 114.0, 19.0), ('Golfe du\nTonkin', 107.8, 20.0), ('Golfe du\nBengale', 89.0, 19.8), ('Mer du Japon\n(mer de l’Est)', 134.0, 39.8), ('Océan\nPacifique', 136.5, 25.5)]
for s, lon, lat in SEA:
    X, Y = to_page(ax, *P(lon, lat))
    if inside(MAIN, X, Y, 4): text(X, Y, s, 7, style='italic', c=UI['sea_label'], ha='center', va='center', fam=SERIF, path_effects=halo_sea, linespacing=0.95)
PHYS = [('Plateau du Tibet', 86.5, 33.0, 8.5), ('Bassin du Tarim', 82.5, 39.6, 7.5), ('Désert de Gobi', 106.5, 42.3, 7.5), ('Bassin du Sichuan', 105.4, 30.3, 6.8),
        ('Plateau du Yunnan–Guizhou', 104.0, 26.0, 6.8), ('Plateau de lœss', 109.5, 37.2, 6.8), ('Plaine de Chine du Nord', 116.0, 37.0, 6.8), ('Monts Qinling', 108.3, 33.75, 6.8),
        ('Himalaya', 84.5, 28.95, 7.5), ('Monts Tian', 84.5, 42.9, 7), ('Kunlun', 84, 36.1, 7), ('Grand Khingan', 120.5, 48.8, 6.8), ('Bassin du Qaidam', 94.5, 37.3, 6.5), ('Bassin de Dzoungarie', 87.5, 45.2, 6.5)]
for s, lon, lat, sz in PHYS:
    X, Y = to_page(ax, *P(lon, lat))
    rot = 0
    text(X, Y, s, sz, style='italic', c='#7A6A57', ha='center', va='center', fam=SERIF, path_effects=halo)
RIV = [('Yangzi (Chang Jiang)', 112.6, 30.05, -8), ('Huang He', 111.9, 40.6, 0), ('Xi Jiang', 110.0, 23.75, 0), ('Huai He', 116.9, 33.05, -8), ('Mékong (Lancang)', 99.3, 26.6, -72), ('Yarlung Tsangpo', 88.5, 29.55, 0)]
for s, lon, lat, r in RIV:
    X, Y = to_page(ax, *P(lon, lat))
    text(X, Y, s, 6.3, style='italic', c='#4D7C93', ha='center', va='center', fam=SERIF, rotation=r, path_effects=halo)

PROV_FR = {'CN-XZ': 'Tibet (Xizang)', 'CN-NM': 'Mongolie-Intérieure', 'CN-BJ': 'Pékin', 'CN-NX': 'Ningxia', 'CN-SN': 'Shaanxi', 'CN-HI': 'Hainan'}
PROV_POS = {'CN-XZ': (88.0, 31.2), 'CN-XJ': (86.0, 41.2), 'CN-QH': (96.5, 35.0), 'CN-GS': (101.5, 38.6), 'CN-NM': (111.5, 42.2), 'CN-HL': (127.8, 47.5), 'CN-JL': (126.3, 43.6),
            'CN-LN': (122.6, 41.3), 'CN-HE': (115.2, 39.2), 'CN-BJ': (116.3, 40.45), 'CN-TJ': (117.6, 39.1), 'CN-SD': (118.2, 36.2), 'CN-SX': (112.3, 37.6), 'CN-SN': (108.9, 35.3),
            'CN-NX': (106.2, 37.3), 'CN-HA': (113.6, 34.0), 'CN-JS': (119.3, 33.3), 'CN-SH': (121.7, 31.0), 'CN-AH': (117.2, 31.9), 'CN-HB': (112.2, 31.2), 'CN-CQ': (107.8, 30.0),
            'CN-SC': (102.0, 31.4), 'CN-GZ': (106.8, 26.8), 'CN-HN': (111.7, 27.6), 'CN-JX': (115.7, 27.6), 'CN-ZJ': (120.2, 29.0), 'CN-FJ': (118.0, 26.1), 'CN-YN': (101.5, 24.6),
            'CN-GX': (108.4, 23.9), 'CN-GD': (114.4, 24.3), 'CN-HI': (109.7, 19.2)}
PROV_ITEMS = []  # placés après les villes (petits décalages autorisés)
for _, r in provinces.iterrows():
    code = r['iso_3166_2']
    if code not in PROV_POS or code in ('CN-BJ', 'CN-TJ', 'CN-SH'): continue  # municipalités homonymes de leur ville
    nm = PROV_FR.get(code, r['name_fr'] or r['name'])
    X, Y = to_page(ax, *P(*PROV_POS[code]))
    small = code in ('CN-BJ', 'CN-TJ', 'CN-SH', 'CN-CQ', 'CN-NX', 'CN-HI')
    PROV_ITEMS.append((nm.upper(), X, Y, 5.6 if small else 6.4))
X, Y = to_page(ax, *P(121.0, 23.5)); PROV_ITEMS.append(('TAÏWAN', X + 9.5, Y, 6.2))

# ------------------------------------------------------------------ placement automatique (badges, étiquettes)
class Placer:
    """Placement glouton sans recouvrement : chaque élément choisit la position candidate
    qui minimise le recouvrement pondéré avec les éléments déjà posés."""
    def __init__(self): self.obs = []
    def add(self, r, w=1.0): self.obs.append((r, w))
    def cost(self, r):
        c = 0.0
        for (o, w) in self.obs:
            ix = min(r[2], o[2]) - max(r[0], o[0]); iy = min(r[3], o[3]) - max(r[1], o[1])
            if ix > 0 and iy > 0: c += ix * iy * w
        return c
PL = Placer()
def tw(s, size): return max(len(l) for l in s.split('\n')) * size * 0.3528 * 0.53
def th(s, size): return size * 0.3528 * (0.85 + 1.0 * (s.count('\n')))
def in_frame(m, r, pad=0.8): return r[0] >= m['x'] + pad and r[2] <= m['x'] + m['w'] - pad and r[1] >= m['y'] + pad and r[3] <= m['y'] + m['h'] - pad
def label_cands(m, X, Y, s, size, gap=1.3, prefer=('E', 'W', 'NE', 'SE', 'N', 'S', 'NW', 'SW')):
    w, h = tw(s, size), th(s, size)
    out = []
    for gi, g in enumerate((gap, gap + 1.8)):
        C = {'E': (X + g, Y - h / 2, 'left'), 'W': (X - g - w, Y - h / 2, 'right'), 'N': (X - w / 2, Y - g - h, 'center'), 'S': (X - w / 2, Y + g, 'center'),
             'NE': (X + g * 0.7, Y - g * 0.7 - h, 'left'), 'SE': (X + g * 0.7, Y + g * 0.7, 'left'), 'NW': (X - g * 0.7 - w, Y - g * 0.7 - h, 'right'), 'SW': (X - g * 0.7 - w, Y + g * 0.7, 'right')}
        for i, k in enumerate(prefer):
            x0, y0, ha = C[k]; r = (x0, y0, x0 + w, y0 + h)
            if in_frame(m, r): out.append((i * 0.4 + gi * 3.5, r, ha, h))
    return out
def best_cand(cands):
    best = None
    for pen, r, ha, h in cands:
        c = PL.cost(r) + pen
        if best is None or c < best[0]: best = (c, r, ha, h)
    return best
def commit(best, weight):
    c, r, ha, h = best
    PL.add(r, weight)
    xt = {'left': r[0], 'right': r[2], 'center': (r[0] + r[2]) / 2}[ha]
    return xt, r[3] - h * 0.18, ha
def place_label(m, X, Y, s, size, gap=1.3, weight=3, maxcost=None, **k):
    best = best_cand(label_cands(m, X, Y, s, size, gap, **k))
    if best is None or (maxcost is not None and best[0] > maxcost): return None
    return commit(best, weight)
def place_many(items, weight):
    """items: (clé, cands). Place d'abord l'étiquette la plus contrainte (moins de positions libres)."""
    todo = dict(items); res = {}
    while todo:
        def nfree(k): return sum(1 for pen, r, ha, h in todo[k] if PL.cost(r) < 0.5)
        k = min(todo, key=lambda k: (nfree(k), k))
        b = best_cand(todo.pop(k))
        res[k] = commit(b, weight) if b else None
    return res

# obstacles fixes : toponymes déjà posés (pays, mers, régions, fleuves, provinces)
for t_ in list(PAGE.texts):
    bb = t_.get_window_extent(renderer=fig.canvas.get_renderer())
    (x0, y0), (x1, y1) = fig.transFigure.inverted().transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
    PL.add((x0 * PW, (1 - y1) * PH, x1 * PW, (1 - y0) * PH), 1.5)

# cadre de l'encart : obstacle linéaire
for i in range(0, len(fx) - 1, 2):
    X, Y = to_page(ax, fx[i], fy[i])
    PL.add((X - 0.5, Y - 0.5, X + 0.5, Y + 0.5), 1.0)
# ------------------------------------------------------------------ villes : marqueurs
CITY_STYLE = {'capitale': ('s', 3.0, UI['ink'], UI['ink']), 'capitale provinciale': ('o', 2.0, UI['ink'], UI['paper']),
              'métropole': ('o', 2.4, UI['ink'], UI['ink']), 'ville principale (Taïwan)': ('o', 1.8, UI['ink'], UI['paper']),
              'ville historique / touristique': ('D', 1.9, UI['ink'], '#D9C9A8'), 'capitale étrangère': ('s', 2.2, '#6F665B', '#6F665B')}
city_items = []
for _, r in cities.iterrows():
    for a, m in ((ax, MAIN), (axi, INSET)):
        X, Y = to_page(a, r.geometry.x, r.geometry.y)
        if not inside(m, X, Y, 2): continue
        if a is axi and r.category == 'capitale étrangère': continue
        if a is ax and r.name_fr in ('Shenzhen',): continue  # delta de la rivière des Perles trop dense à cette échelle
        shp, ms, ec, fc = CITY_STYLE[r.category]
        PAGE.plot([X], [Y], marker=shp, ms=ms * (1.15 if a is axi else 1), mec=ec, mfc=fc, mew=0.6, zorder=61, ls='none')
        PL.add((X - 0.9, Y - 0.9, X + 0.9, Y + 0.9), 8)
        city_items.append((a, m, r, X, Y))

# ------------------------------------------------------------------ badges thés
STATUS_LS = {'indicatif': ('solid', UI['ink'], 0.55), 'étayé': ('solid', UI['ink'], 0.8), 'non documenté': ((0, (1.2, 1.0)), UI['ink'], 0.55), 'contesté': ('solid', UI['disputed'], 1.0)}
BH = 3.4  # hauteur badge (mm)
def badge_w(no): return 2.0 + 1.55 * len(str(no)) + 3.2
def draw_badge(X, Y, t, z=70):
    c = col(t['family'], t['original_class'])
    w = badge_w(t['display_no'])
    ls, ec, lw = STATUS_LS[t['age_evidence_status']]
    PAGE.add_patch(FancyBboxPatch((X - w / 2, Y - BH / 2), w, BH, boxstyle='round,pad=0,rounding_size=1.2', fc=c['hex'], ec=ec, lw=lw, ls=ls, zorder=z))
    cx = X + w / 2 - 1.7
    PAGE.add_patch(Circle((cx, Y), 1.35, fc='#FFFFFF', ec='none', zorder=z + 1, alpha=0.92))
    text(cx, Y + 0.05, str(t['original_class']), 5.6, 'bold', c=UI['ink'], ha='center', va='center_baseline', z=z + 2)
    text(X - w / 2 + 0.9, Y + 0.05, str(t['display_no']), 7, 'bold', c=c['text'], ha='left', va='center_baseline', z=z + 2)
    if t['scented'] == 'jasmin':
        PAGE.add_patch(Circle((X - w / 2 + 0.2, Y - BH / 2 + 0.1), 0.75, fc='#FFFFFF', ec=UI['ink'], lw=0.4, zorder=z + 3))
        text(X - w / 2 + 0.2, Y - BH / 2 + 0.15, '*', 5.5, 'bold', c=UI['ink'], ha='center', va='center_baseline', z=z + 4)
    return w
by_place = {}
for t in A['teas']:
    for r in t['places']:
        p = PLACES[r['place_id']]
        if p['geom_kind'] != 'point': continue
        by_place.setdefault(r['place_id'], []).append(t)
for k in by_place: by_place[k].sort(key=lambda t: t['display_no'])
INSET_IDS = {'PL01', 'PL02', 'PL03', 'PL04', 'PL05', 'PL06', 'PL08', 'PL12', 'PL13', 'PL15', 'PL16', 'PL17', 'PL18', 'PL19', 'PL20', 'PL22', 'PL24', 'PL25', 'PL30', 'PL31'}
# points des lieux de thé (obstacles prioritaires)
pts = {}
for pid in by_place:
    a, m = (axi, INSET) if pid in INSET_IDS else (ax, MAIN)
    p = PLACES[pid]; X, Y = to_page(a, *P(p['lon'], p['lat']))
    pts[pid] = (a, m, X, Y)
    PL.add((X - 1.1, Y - 1.1, X + 1.1, Y + 1.1), 20)
# étiquettes des lieux de thé
SHORT = {'PL01': 'Hangzhou', 'PL02': 'Suzhou', 'PL03': 'Mt Huangshan', 'PL04': 'Taiping', 'PL05': 'Jinzhai', 'PL06': 'Lu’an', 'PL07': 'Xinyang', 'PL08': 'Anji',
         'PL09': 'Ya’an', 'PL10': 'Enshi', 'PL11': 'Île de Junshan', 'PL12': 'Huoshan', 'PL13': 'Fuzhou', 'PL14': 'Hengzhou', 'PL15': 'Fuding', 'PL16': 'Zhenghe', 'PL17': 'Anxi',
         'PL18': 'Alishan', 'PL19': 'Heping (Lishan)', 'PL20': 'Dayuling', 'PL22': 'Chaozhou', 'PL23': 'Fengqing', 'PL24': 'Qimen', 'PL25': 'Monts Wuyi', 'PL26': 'Yingde',
         'PL27': 'Yichang', 'PL29': 'Anhua', 'PL30': 'Emei', 'PL31': 'Lugu', 'PL32': 'Kunming', 'PL33': 'Menghai', 'PL35': 'Lincang', 'PL36': 'Pu’er', 'PL37': 'Xishuangbanna',
         'PL38': 'Chibi', 'PL39': 'Yingjing', 'PL40': 'Cangwu', 'PL41': 'Wuzhou'}
CITY_SAME = {'PL01': 'Hangzhou', 'PL13': 'Fuzhou', 'PL32': 'Kunming', 'PL02': 'Suzhou'}
LSZ = {pid: (6.6 if pts[pid][0] is axi else 6.3) for pid in pts}
lab = place_many([(pid, label_cands(pts[pid][1], pts[pid][2], pts[pid][3], SHORT[pid], LSZ[pid], gap=1.4)) for pid in pts], 9)
for pid, res in lab.items():
    if res: text(res[0], res[1], SHORT[pid], LSZ[pid], 'semibold', c=UI['accent'], ha=res[2], path_effects=halo, z=67)
DIRS = [(1, 0), (-1, 0), (0, -1), (0, 1), (0.71, -0.71), (0.71, 0.71), (-0.71, -0.71), (-0.71, 0.71)]
order = sorted(by_place, key=lambda k: -len(by_place[k]))
for pid in order:
    a, m, X, Y = pts[pid]; teas = by_place[pid]; n = len(teas)
    best = None
    for ncol in ([1, 2] if n <= 3 else [2, 3] if n <= 6 else [3, 4]):
        nrow = math.ceil(n / ncol)
        cw = max(badge_w(t['display_no']) for t in teas) + 0.5; rh = BH + 0.5
        gw, gh = ncol * cw, nrow * rh
        for (ux, uy) in DIRS:
            for d in (1.6, 3, 4.5, 6.5, 9, 12, 16):
                cx = X + ux * (d + gw / 2); cy = Y + uy * (d + gh / 2)
                r = (cx - gw / 2, cy - gh / 2, cx + gw / 2, cy + gh / 2)
                if not in_frame(m, r, 1.0): continue
                c = PL.cost(r) * 4 + d * 1.8 + (0.5 if ncol > 1 and n <= 2 else 0)
                if best is None or c < best[0]: best = (c, r, ncol, cw, rh)
    c, r, ncol, cw, rh = best
    PL.add(r, 25)
    for i, t in enumerate(teas):
        bx = r[0] + (i % ncol) * cw + cw / 2; byy = r[1] + (i // ncol) * rh + rh / 2
        draw_badge(bx, byy, t)
    ex = min(max(X, r[0]), r[2]); ey = min(max(Y, r[1]), r[3])
    if math.hypot(ex - X, ey - Y) > 0.8:
        PAGE.plot([X, ex], [Y, ey], color=UI['ink'], lw=0.4, zorder=65, solid_capstyle='round')
    PAGE.plot([X], [Y], marker='o', ms=2.1, mfc=UI['ink'], mec=UI['paper'], mew=0.5, zorder=66)
    p = PLACES[pid]
    if p['spatial_precision_km'] and p['spatial_precision_km'] >= 30:
        PAGE.plot([X], [Y], marker='o', ms=4.2, mfc='none', mec=UI['ink'], mew=0.35, zorder=66, ls='none')
# étiquettes des villes (après les thés ; les villes homonymes d'un lieu de thé ne sont pas répétées)
cat_rank = {'capitale': 0, 'métropole': 1, 'capitale provinciale': 2, 'ville principale (Taïwan)': 3, 'ville historique / touristique': 4, 'capitale étrangère': 5}
city_items.sort(key=lambda it: (cat_rank[it[2].category], -it[2].pop_max))
for a, m, r, X, Y in city_items:
    nm = {'Xi\'an': 'Xi’an'}.get(r.name_fr, r.name_fr)
    if any(nm == v and pts.get(k, (None,))[0] is a for k, v in CITY_SAME.items()): continue
    size = 7.2 if r.category in ('capitale', 'métropole') else 6.5
    if r.category == 'capitale étrangère': size = 6.0
    if a is axi: size += 0.4
    w = 'semibold' if r.category in ('capitale', 'capitale provinciale', 'métropole') else 'normal'
    res = place_label(m, X, Y, nm, size, gap=1.3, weight=4, maxcost=None if r.category in ('capitale', 'métropole', 'capitale provinciale') else 4.0)
    if res: text(res[0], res[1], nm, size, w, c=UI['ink'] if r.category != 'capitale étrangère' else '#6F665B', ha=res[2], path_effects=halo, z=62)

# provinces : position nominale, sinon petit décalage vers une zone libre
for nm, X, Y, sz in PROV_ITEMS:
    w, h = tw(nm, sz) * 1.08, th(nm, sz)
    best = None
    for k_, (dx, dy) in enumerate([(0, 0), (0, -2.2), (0, 2.2), (-3, 0), (3, 0), (-3, -2.2), (3, -2.2), (-3, 2.2), (3, 2.2), (0, -4.4), (0, 4.4), (-6, 0), (6, 0), (-6, -4.4), (6, -4.4), (-6, 4.4), (6, 4.4), (0, -7), (0, 7), (-9, 0), (9, 0)]):
        r = (X + dx - w / 2, Y + dy - h / 2, X + dx + w / 2, Y + dy + h / 2)
        if not in_frame(MAIN, r): continue
        c = PL.cost(r) + k_ * 0.25
        if best is None or c < best[0]: best = (c, dx, dy, r)
    c, dx, dy, r = best
    PL.add(r, 2)
    text(X + dx, Y + dy, nm, sz, 'semibold', c='#6E6458', ha='center', va='center', path_effects=halo, alpha=0.95, z=59)
# ------------------------------------------------------------------ annotations limite climatique
if A.get('_kq'):
    X, Y = to_page(ax, *P(121.3, 33.4))
    text(X, Y, 'Limite des climats C (tempérés),\ndérivée de la grille Köppen :\nrepère de la transition\nQinling–Huaihe', 5.9, 'normal', c=UI['accent'], ha='left', path_effects=halo, style='italic', linespacing=0.95)
text(MAIN['x'] + MAIN['w'] - 1.5, MAIN['y'] + MAIN['h'] - 1.8, 'Projection conique équivalente d’Albers (φ₁ 25° N, φ₂ 47° N, λ₀ 105° E), WGS 84', 5.8, c=UI['ink_soft'], ha='right', path_effects=halo)
text(MAIN['x'] + 1.5, MAIN['y'] + MAIN['h'] - 1.8, 'Hors cadre : îles de la mer de Chine méridionale (souverainetés contestées).', 5.8, c=UI['ink_soft'], ha='left', path_effects=halo)
text(INSET['x'] + 1.5, INSET['y'] + 4.0, 'A · Chine orientale et Taïwan', 8, 'semibold', c=UI['ink'], fam=SERIF, path_effects=halo)

# échelle (carte principale) : exacte sur les parallèles standard
def scalebar(a, m, km, x_mm, y_mm, label_every):
    x0, y0 = a.transData.inverted().transform(fig.transFigure.transform((x_mm / PW, 1 - y_mm / PH)))
    x1 = x0 + km * 1000
    X0, Y0 = to_page(a, x0, y0); X1, _ = to_page(a, x1, y0)
    n = km // label_every
    for i in range(n):
        xa = X0 + (X1 - X0) * i / n; xb = X0 + (X1 - X0) * (i + 1) / n
        PAGE.add_patch(Rectangle((xa, Y0 - 0.7), xb - xa, 1.4, fc=UI['ink'] if i % 2 == 0 else UI['paper'], ec=UI['ink'], lw=0.4, zorder=70))
        text(xa, Y0 - 1.6, f'{i * label_every}', 5.8, c=UI['ink'], ha='center', z=70, path_effects=halo)
    text(X1, Y0 - 1.6, f'{km} km', 5.8, c=UI['ink'], ha='center', z=70, path_effects=halo)
    return X1
scalebar(ax, MAIN, 1000, MAIN['x'] + 8, MAIN['y'] + MAIN['h'] - 8, 250)
scalebar(axi, INSET, 200, INSET['x'] + 4, INSET['y'] + INSET['h'] - 5, 100)

# ------------------------------------------------------------------ titre
text(10, 17.5, 'Atlas des thés de Chine', 25, 'semibold', fam=SERIF, c=UI['ink'])
text(10, 24.0, 'Terroirs, climat et maturation — 51 entrées de la liste fournie, vérifiées et localisées au niveau réellement établi', 9.5, style='italic', fam=SERIF, c=UI['ink_soft'])
text(410, 14.0, 'Planche A3 · édition du 30 novembre 2026', 7.5, c=UI['ink_soft'], ha='right')
text(410, 18.5, 'Couleur = famille · intensité = classe de durée (1 à 6) · bordure = niveau de preuve', 7.5, c=UI['ink_soft'], ha='right')
text(410, 23.0, 'Les durées sont indicatives : ni date limite, ni conseil sanitaire, ni garantie de bonification.', 7.5, 'semibold', c=UI['accent'], ha='right')

# ------------------------------------------------------------------ colonne droite : légende matricielle
LX, LY = 364, 27
text(LX, LY + 3.5, 'Famille × durée', 9, 'semibold', fam=SERIF)
text(LX, LY + 7.3, 'classe de la liste fournie (1 à 6)', 6.5, c=UI['ink_soft'])
used = {}
for t in A['teas']: used[(t['family'], t['original_class'])] = used.get((t['family'], t['original_class']), 0) + 1
FAM_SHORT = {'vert': 'Vert', 'jaune': 'Jaune', 'blanc': 'Blanc', 'oolong': 'Oolong', 'rouge': 'Rouge', 'heicha': 'Hei cha', 'sheng': 'Pu’er sheng', 'shu': 'Pu’er shu'}
cw, ch = 5.0, 4.6; mx = LX + 15.0; my = LY + 13
for j in range(6):
    text(mx + j * cw + cw / 2, my - 1.2, str(j + 1), 6.8, 'bold', ha='center')
for i, (k, v) in enumerate(FAM.items()):
    yy = my + i * ch
    text(LX, yy + ch * 0.68, FAM_SHORT[k], 6.8)
    for j in range(6):
        c = v['ramp'][j]; n = used.get((k, j + 1), 0)
        PAGE.add_patch(Rectangle((mx + j * cw, yy), cw - 0.5, ch - 0.5, fc=c['hex'] if n else UI['paper'], ec=UI['ink'] if n else '#C9C0B2', lw=0.5 if n else 0.3, zorder=60,
                                 hatch=None if n else '////'))
        if not n:
            PAGE.add_patch(Rectangle((mx + j * cw, yy), cw - 0.5, ch - 0.5, fc=c['hex'], ec='none', alpha=0.28, zorder=59))
        else:
            text(mx + j * cw + cw / 2 - 0.25, yy + ch * 0.66, str(n), 5.8, 'bold', c=c['text'], ha='center', z=61)
yy = my + 8 * ch + 2.2
for k_, l_ in enumerate(['Chiffre = nombre d’entrées ; case hachurée', '= combinaison non utilisée.', '1 : 6–12 mois · 2 : 1–2 ans · 3 : 2–5 ans', '4 : 5–15 ans · 5 : 15–30 ans · 6 : > 30 ans']):
    text(LX, yy + 0.8 + k_ * 2.8, l_, 7, c=UI['ink_soft'])
# anatomie du badge
by = yy + 0.8 + 3 * 2.8 + 6.5
text(LX, by, 'Lecture d’un badge', 8, 'semibold', fam=SERIF)
demo = dict(family='oolong', original_class=4, display_no=33, age_evidence_status='non documenté', scented='')
draw_badge(LX + 4.5, by + 5, demo)
text(LX + 10.5, by + 3.6, 'n° de l’index ; couleur = famille,', 7); text(LX + 10.5, by + 6.4, 'intensité et chiffre = classe', 7)
ylg = by + 11
for k, lbl in (('indicatif', 'durée indicative'), ('non documenté', 'durée non documentée'), ('contesté', 'durée contestée (études)')):
    demo = dict(family='blanc', original_class=2, display_no=16, age_evidence_status=k, scented='')
    draw_badge(LX + 4.5, ylg, demo); text(LX + 10.5, ylg + 1.0, lbl, 5.8); ylg += 4.6
demo = dict(family='vert', original_class=1, display_no=13, age_evidence_status='non documenté', scented='jasmin')
draw_badge(LX + 4.5, ylg, demo); text(LX + 10.5, ylg + 1.0, '* parfumé au jasmin', 5.8); ylg += 5.2
PAGE.plot([LX + 2.2], [ylg], marker='o', ms=2.1, mfc=UI['ink'], mec=UI['paper'], mew=0.5, zorder=66)
PAGE.plot([LX + 2.2], [ylg], marker='o', ms=4.2, mfc='none', mec=UI['ink'], mew=0.35, zorder=66)
text(LX + 5.5, ylg + 0.4, 'lieu ; cercle = précision ≥ 30 km', 7, va='center'); ylg += 3.0
text(LX + 5.5, ylg + 0.4, '(représentatif, pas un jardin)', 7, va='center', c=UI['ink_soft'])

# ------------------------------------------------------------------ petite carte climatique
KG_GROUPS = [('Tropical (A)', ['Af', 'Am', 'As', 'Aw'], '#B9D8B0'), ('Subtropical humide (Cfa)', ['Cfa'], '#9FC38F'), ('Subtrop. à hiver sec (Cwa)', ['Cwa'], '#CCDB97'),
             ('Tempéré d’altitude (Cwb, Cfb…)', ['Cwb', 'Cwc', 'Cfb', 'Cfc', 'Csa', 'Csb', 'Csc'], '#8CB5A8'), ('Continental à hiver sec (Dwa/b)', ['Dwa', 'Dwb', 'Dfa', 'Dsa', 'Dsb'], '#AFBBDB'),
             ('Continental froid (Dwc, Dfb, Dfc…)', ['Dwc', 'Dwd', 'Dfb', 'Dfc', 'Dfd', 'Dsc', 'Dsd'], '#8D99C4'), ('Steppe (BS)', ['BSh', 'BSk'], '#E6CD95'), ('Désert (BW)', ['BWh', 'BWk'], '#F1E0B2'),
             ('Toundra / glace (ET, EF)', ['ET', 'EF'], '#D2D3DD')]
inv = {v: int(k) for k, v in KC.items()}
CW_ = 50.0; CX_, CY_ = 358, INSET['y'] + INSET['h'] + 10
kgb = GRID['bounds']; khh, kww = kg.shape
ch_ = CW_ * (MAIN['bounds'][3] - MAIN['bounds'][1]) / (MAIN['bounds'][2] - MAIN['bounds'][0])
text(CX_, CY_ - 2.0, 'Climat (Köppen–Geiger)', 8, 'semibold', fam=SERIF)
axc = axmm(CX_, CY_, CW_, ch_, z=4)
axc.set_xlim(MAIN['bounds'][0], MAIN['bounds'][2]); axc.set_ylim(MAIN['bounds'][1], MAIN['bounds'][3]); axc.set_aspect('equal')
kimg = np.zeros(kg.shape + (4,), np.float32); kimg[..., :3] = to_rgb(UI['sea']); kimg[..., 3] = 1
for _, codes_, c in KG_GROUPS:
    m = np.isin(kg, [inv[c_] for c_ in codes_ if c_ in inv]); kimg[m, :3] = to_rgb(c)
kchina = rasterio.features.rasterize([(china_geom, 1)], out_shape=kg.shape, transform=from_bounds(*kgb, kww, khh), fill=0).astype(bool)
kimg[~kchina & (kg != inv['Ocean'])] = list(to_rgb(UI['land_out'])) + [1]
axc.imshow(kimg, extent=(kgb[0], kgb[2], kgb[1], kgb[3]), origin='upper', interpolation='nearest', zorder=1)
countries[countries.adm0_a3.isin(['CHN', 'TWN'])].boundary.plot(ax=axc, color=UI['border'], lw=0.35, zorder=2)
for pid in by_place:
    p = PLACES[pid]; axc.plot(*P(p['lon'], p['lat']), marker='o', ms=1.1, color=UI['ink'], zorder=3)
PAGE.add_patch(Rectangle((CX_, CY_), CW_, ch_, fc='none', ec=UI['ink'], lw=0.5, zorder=55))
ky = CY_ + ch_ + 3.2
for i, (lbl, _, c) in enumerate(KG_GROUPS):
    PAGE.add_patch(Rectangle((CX_, ky + i * 3.0 - 2.0), 3.2, 2.3, fc=c, ec='#7D7468', lw=0.3, zorder=60))
    text(CX_ + 4.4, ky + i * 3.0, lbl, 5.7)
text(CX_, ky + 9 * 3.0 + 0.3, 'Grille 100″ (Rubel et al.) ; points = lieux de thé.', 5.4, c=UI['ink_soft'])
CLIM_END = ky + 9 * 3.0 + 0.3

# ------------------------------------------------------------------ légende fond de carte (sous l'encart)
FX, FY = 255, INSET['y'] + INSET['h'] + 6
text(FX, FY, 'Fond de carte', 8.5, 'semibold', fam=SERIF)
yy = FY + 4.5
for i, (th, c) in enumerate(HYPSO):
    PAGE.add_patch(Rectangle((FX + i * 11.4, yy), 11.2, 3.0, fc=c, ec='#8F8576', lw=0.3, zorder=60))
    if i: text(FX + i * 11.4 - 0.1, yy + 6.2, f'{th:,}'.replace(',', ' '), 7, ha='center', c=UI['ink_soft'])
text(FX + 8 * 11.4 + 1.2, yy + 2.6, 'm', 7, c=UI['ink_soft'])
for k_, l_ in enumerate(['Altitude : MNE Copernicus GLO-90 agrégé à ~1 km, estompage', 'multidirectionnel. Les trois étages topographiques se lisent dans', 'ces classes ; aucune limite d’étage n’est tracée (pas de géométrie).']):
    text(FX, yy + 9.8 + k_ * 2.8, l_, 7, c=UI['ink_soft'])
yy += 21.5
def lg_line(x, y, color, lw, ls='solid', under=None):
    if under: PAGE.plot([x, x + 8], [y, y], color=under, lw=lw + 1.1, zorder=60, solid_capstyle='butt')
    PAGE.plot([x, x + 8], [y, y], color=color, lw=lw, ls=ls, zorder=61, solid_capstyle='butt')
items = [(UI['border'], 0.8, 'solid', '#FFFFFF', 'Frontière internationale (de facto, Natural Earth)'), (UI['disputed'], 0.8, (0, (3, 2)), None, 'Limite contestée / ligne de contrôle'),
         (UI['province'], 0.5, 'solid', None, 'Limite de province, région autonome, municipalité'), (UI['accent'], 1.1, (0, (6, 2, 1, 2)), None, 'Limite des climats C, dérivée de la grille Köppen'),
         (UI['river'], 0.8, 'solid', None, 'Fleuve, rivière ; lac')]
for i, (c, w_, ls, und, lbl) in enumerate(items):
    lg_line(FX, yy + i * 3.6, c, w_, ls, und); text(FX + 10, yy + i * 3.6 + 0.9, lbl, 6)
PAGE.add_patch(Rectangle((FX, yy + 5 * 3.6 - 1.4), 8, 2.8, fc='none', ec=UI['disputed'], hatch='/////', lw=0, alpha=0.6, zorder=60))
text(FX + 10, yy + 5 * 3.6 + 0.9, 'Territoire contesté (administration ≠ revendication)', 6)
text(FX + 10, yy + 6 * 3.6 + 0.9, 'Taïwan : administré par Taipei, revendiqué par la RPC', 6, c=UI['ink_soft'])
# villes
cy0 = yy + 7 * 3.6 + 2.5
for i, (cat, lbl) in enumerate([('capitale', 'Capitale (Pékin), siège de gouvernement (Taipei), RAS'), ('capitale provinciale', 'Capitale provinciale'), ('métropole', 'Métropole > 5 M hab. (NE pop_max)'),
                                 ('ville historique / touristique', 'Ville historique ou touristique (sélection)'), ('capitale étrangère', 'Capitale d’un État voisin')]):
    shp, ms, ec, fc = CITY_STYLE[cat]
    xx = FX; yy2 = cy0 + i * 3.4
    PAGE.plot([xx + 4], [yy2], marker=shp, ms=ms, mec=ec, mfc=fc, mew=0.6, zorder=61, ls='none')
    text(xx + 10, yy2 + 0.9, lbl, 6)

# ------------------------------------------------------------------ index (sous la carte principale)
IX, IY = 10, MAIN['y'] + MAIN['h'] + 7.4
text(IX, IY, 'Index des 51 entrées', 9, 'semibold', fam=SERIF)
text(IX + 33, IY, 'n° · nom normalisé · classe d’origine (→ classe révisée si étayée) · statut de la durée', 6.2, c=UI['ink_soft'])
FAM_ABBR = {'vert': 'vert', 'jaune': 'jaune', 'blanc': 'blanc', 'oolong': 'oolong', 'rouge': 'rouge', 'heicha': 'hei cha', 'sheng': 'sheng', 'shu': 'shu'}
ST_ABBR = {'indicatif': 'ind.', 'non documenté': 'n.d.', 'contesté': 'cont.'}
def short_place(t):
    names = []
    for r in t['places']:
        p = PLACES[r['place_id']]
        n = p['name_fr'].split(' (')[0]
        n = n.replace('Xian de ', '').replace('District de ', 'distr. ').replace('Canton d’', '').replace('Massif du ', '').replace('Île de ', 'île ').replace('Col de ', '')
        if p['geom_kind'] != 'point': n += ' (rég.)'
        if n not in names: names.append(n)
    return ', '.join(names)
NCOL = 4; ROWS = 13; colw = (MAIN['w'] + 0) / NCOL
for i, t in enumerate(sorted(A['teas'], key=lambda t: t['display_no'])):
    cxi = IX + (i // ROWS) * colw; cyi = IY + 4.8 + (i % ROWS) * 3.35
    c = col(t['family'], t['original_class'])
    PAGE.add_patch(FancyBboxPatch((cxi, cyi - 2.3), 5.2, 2.9, boxstyle='round,pad=0,rounding_size=0.8', fc=c['hex'], ec=STATUS_LS[t['age_evidence_status']][1], lw=0.4,
                                  ls=STATUS_LS[t['age_evidence_status']][0], zorder=60))
    text(cxi + 2.6, cyi - 0.25, str(t['display_no']), 6.0, 'bold', c=c['text'], ha='center', z=61)
    nm = t['name_fr'].replace(' (Xihu Longjing)', '').replace('Thé au jasmin de ', 'Jasmin de ').replace(' (ex-xian de Heng)', '').replace('Zhengshan Xiaozhong (Lapsang souchong)', 'Zhengshan Xiaozhong / Lapsang')
    nm = nm.replace('Dongfang Meiren / Oriental Beauty (Bai Hao)', 'Oriental Beauty (Bai Hao)').replace('Tieguanyin d’Anxi, style qingxiang (peu torréfié)', 'Tieguanyin qingxiang')
    nm = nm.replace('Kang Zhuan et thé tibétain (zang cha) de Ya’an', 'Kang Zhuan / thé tibétain').replace('Fenghuang Dancong « Ya Shi Xiang » (Yinhua Xiang)', 'Dancong Ya Shi Xiang').replace('Fenghuang Dancong « Mi Lan Xiang »', 'Dancong Mi Lan Xiang')
    nm = nm.replace('Oolong de haute montagne d’Alishan', 'Oolong d’Alishan').replace('Liu An (Qimen An Cha), thé en panier', 'Liu An (Qimen An Cha)').replace('Pu’er sheng (cru) de vieux arbres', 'Pu’er sheng, vieux arbres')
    nm = nm.replace('Qing Zhuan (brique verte du Hubei)', 'Qing Zhuan (Hubei)').replace('Tieguanyin traditionnel torréfié', 'Tieguanyin torréfié').replace('Oolongs vieillis et retorréfiés', 'Oolongs vieillis retorréfiés')
    if len(nm) > 26: nm = nm[:25] + '…'
    pl = short_place(t)
    if len(pl) > 30: pl = pl[:29] + '…'
    rev = f" → {t['age_reviewed_class']}" if t['age_reviewed_class'] else ''
    text(cxi + 6.3, cyi, nm + ('*' if t['scented'] else ''), 6.4, 'semibold', z=61)
    text(cxi + colw - 3.0, cyi, f"{t['original_class']}{rev} · {ST_ABBR[t['age_evidence_status']]}", 5.7, c=UI['ink_soft'], ha='right', z=61)
for k in range(1, NCOL):
    xx = IX + k * colw - 1.5
    PAGE.plot([xx, xx], [IY + 2.0, IY + 4.8 + ROWS * 3.35 - 2], color='#CFC6B8', lw=0.3, zorder=60)
IY2 = IY + 4.8 + ROWS * 3.35 + 0.6
text(IX, IY2, 'ind. = indicatif, n.d. = non documenté, cont. = contesté. Lieux, rôles (origine, production, parfumage, commerce, cultivar) et sources : base commune et site web.', 5.6, c=UI['ink_soft'])
text(IX, IY2 + 2.9, 'Entrées sans point (lien régional seulement) : 21 Jin Xuan (cultivar), 30 Hunan Hong, 48 oolongs vieillis.', 5.6, c=UI['ink_soft'])

# ------------------------------------------------------------------ notes et sources (bas de colonne droite)
NX, NY = 255, cy0 + 5 * 3.4 + 3.2
notes = [
 ('Conventions', 'Frontières : Natural Earth 1:10m (convention de facto). Taïwan figuré comme entité distincte ; Hong Kong et Macao sont des RAS ; '
  'Aksai Chin et Arunachal Pradesh (revendications croisées) sont hachurés.'),
 ('Liste d’origine', 'Produite par IA, traitée comme hypothèse et vérifiée entrée par entrée (rapport d’audit). « Potentiel quasi illimité » et « pic à 15–30 ans » '
  'ne sont pas démontrés par les études consultées.'),
 ('Sources', 'Natural Earth (domaine public) ; Copernicus DEM GLO-90 © DLR e.V. 2010-2014 et © Airbus Defence and Space GmbH 2014-2018, fourni dans le cadre de Copernicus par l’UE et l’ESA ; '
  'GeoNames (CC BY 4.0) ; accord UE–Chine sur les IG (2020) ; CNIPA ; études citées dans l’audit.'),
]
yy = NY
import textwrap
for h, body in notes:
    text(NX, yy, h, 7.2, 'semibold'); yy += 3.1
    for line in textwrap.wrap(body, 78):
        text(NX, yy, line, 5.6, c=UI['ink_soft']); yy += 2.8
    yy += 1.0
text(410, 284.2, 'Données, code, audit des 51 entrées et recette :', 7, c=UI['ink_soft'], ha='right')
text(410, 287.0, 'dépôt atlas-thes-chine (reports/, data/tea/)', 7, c=UI['ink_soft'], ha='right')
A['_layout'] = dict(notes_end=yy, inset_h=INSET['h'], index_end=IY2 + 2.9)
# ------------------------------------------------------------------ export
os.makedirs(DIST, exist_ok=True)
meta = {'Title': 'Atlas des thés de Chine — Terroirs, climat et maturation', 'Author': 'Projet atlas-thes-chine', 'Subject': 'Planche A3 paysage',
        'Keywords': 'thé, Chine, cartographie, Köppen, Copernicus DEM, Natural Earth'}
if os.environ.get('FAST'):
    fig.savefig(os.path.join(os.environ['FAST'], 'fast.png'), dpi=300); print('fast', A['_layout']); sys.exit(0)
fig.savefig(os.path.join(DIST, 'atlas-thes-chine-A3.pdf'), dpi=300, metadata=meta)
fig.savefig(os.path.join(DIST, 'atlas-thes-chine-A3.svg'), dpi=300)
fig.savefig(os.path.join(DIST, 'atlas-thes-chine-A3.png'), dpi=300)
fig.savefig(os.path.join(DIST, 'atlas-thes-chine-A3-apercu.png'), dpi=80)
json.dump(A['_layout'], open(os.path.join(REPORTS, 'pdf_layout.json'), 'w'), indent=1)
print('ok', A['_layout'])
