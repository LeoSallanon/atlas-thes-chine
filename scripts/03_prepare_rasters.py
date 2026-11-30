"""Prépare les rasters : relief (MNE Copernicus GLO-90 agrégé), estompage et grille Köppen–Geiger.
Sorties : GeoTIFF WGS84 (stockage), rendus Albers (PDF) et Web Mercator (site)."""
import os, sys, json, zipfile, io, hashlib
import numpy as np, rasterio
from rasterio.warp import reproject, Resampling, calculate_default_transform
from rasterio.transform import from_origin, from_bounds
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from common import *
Image.MAX_IMAGE_PIXELS = None
rep = {}
# ---------- Köppen–Geiger (grille 100″ Rubel et al., distribuée dans le paquet kgcpy 1.1.8) ----------
whl = os.path.join(RAW, 'koppen', 'kgcpy-1.1.8-py3-none-any.whl')
z = zipfile.ZipFile(whl)
im = Image.open(io.BytesIO(z.read('kgcpy/kmz_int_reshape.png')))
W, H = im.size  # 12960 x 6480 -> 100 arc-sec
arr = np.array(im)
res = 360.0 / W
c0 = int(round((BBOX[0] + 180) / res)); c1 = int(round((BBOX[2] + 180) / res))
r0 = int(round((90 - BBOX[3]) / res)); r1 = int(round((90 - BBOX[1]) / res))
kg = arr[r0:r1, c0:c1].astype(np.uint8)
codes = [l.split(',') for l in z.read('kgcpy/kg_zoneNum.csv').decode().strip().splitlines()[1:]]
codes = {int(c[2]): c[1] for c in codes}
prof = dict(driver='GTiff', height=kg.shape[0], width=kg.shape[1], count=1, dtype='uint8', crs='EPSG:4326',
            transform=from_origin(-180 + c0 * res, 90 - r0 * res, res, res), nodata=0, compress='deflate')
with rasterio.open(os.path.join(PROC, 'koppen_rubel_100s.tif'), 'w', **prof) as d:
    d.write(kg, 1)
u, n = np.unique(kg, return_counts=True)
rep['koppen'] = {'shape': kg.shape, 'res_deg': res, 'classes_present': {codes.get(int(k), str(k)): int(v) for k, v in zip(u, n)}}
json.dump(codes, open(os.path.join(PROC, 'koppen_codes.json'), 'w'))
# ---------- Relief ----------
src = rasterio.open(os.path.join(PROC, 'dem_glo90_0p01deg.tif'))
dem = src.read(1)
rep['dem'] = {'shape': dem.shape, 'min': float(np.nanmin(dem)), 'max': float(np.nanmax(dem)), 'nan_fraction': float(np.isnan(dem).mean())}
def warp(data, src_tr, src_crs, dst_crs, bounds, width, height, resampling, nodata=np.nan, dtype=np.float32):
    dst = np.full((height, width), nodata, dtype)
    reproject(data, dst, src_transform=src_tr, src_crs=src_crs, dst_transform=from_bounds(*bounds, width, height), dst_crs=dst_crs,
              resampling=resampling, src_nodata=nodata, dst_nodata=nodata)
    return dst
def hillshade(z, cellsize, az=315, alt=40, zf=1.0):
    zz = np.where(np.isnan(z), 0, z) * zf
    gy, gx = np.gradient(zz, cellsize)
    slope = np.pi / 2 - np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(-gx, gy)
    azr = np.radians(360 - az + 90); altr = np.radians(alt)
    hs = np.sin(altr) * np.sin(slope) + np.cos(altr) * np.cos(slope) * np.cos(azr - aspect)
    return np.clip(hs, 0, 1)
def multi_hs(z, cs):
    # estompage multidirectionnel doux (pondération NW dominante)
    return 0.5 * hillshade(z, cs, 315) + 0.2 * hillshade(z, cs, 270) + 0.2 * hillshade(z, cs, 0) + 0.1 * hillshade(z, cs, 225)
# Albers : emprise de la carte principale (m) — doit correspondre à scripts/render_pdf.py
ALB_BOUNDS = (-2900000.0, 1780000.0, 2520000.0, 6120000.0)
PX = 1000.0  # 1 km : ≥ 300 dpi effectifs à l'échelle ~1:21 M
w = int((ALB_BOUNDS[2] - ALB_BOUNDS[0]) / PX); h = int((ALB_BOUNDS[3] - ALB_BOUNDS[1]) / PX)
da = warp(dem, src.transform, src.crs, ALBERS, ALB_BOUNDS, w, h, Resampling.bilinear)
np.save(os.path.join(PROC, 'dem_albers_1km.npy'), da)
hs = multi_hs(da, PX, )
np.save(os.path.join(PROC, 'hillshade_albers_1km.npy'), hs.astype(np.float32))
kga = warp(kg, prof['transform'], 'EPSG:4326', ALBERS, ALB_BOUNDS, w // 4, h // 4, Resampling.nearest, nodata=0, dtype=np.uint8)
np.save(os.path.join(PROC, 'koppen_albers_4km.npy'), kga)
json.dump({'bounds': ALB_BOUNDS, 'px': PX, 'shape': [h, w], 'koppen_px': PX * 4}, open(os.path.join(PROC, 'albers_grid.json'), 'w'))
rep['albers'] = {'bounds': ALB_BOUNDS, 'shape': [h, w]}
# Web Mercator (EPSG:3857) pour MapLibre : emprise de l'atlas web
WEB_LL = (66.0, 8.0, 144.0, 56.0)
from pyproj import Transformer
t = Transformer.from_crs(4326, 3857, always_xy=True)
x0, y0 = t.transform(WEB_LL[0], WEB_LL[1]); x1, y1 = t.transform(WEB_LL[2], WEB_LL[3])
MB = (x0, y0, x1, y1)
wm = 4096; hm = int(round(wm * (y1 - y0) / (x1 - x0)))
dm = warp(dem, src.transform, src.crs, 'EPSG:3857', MB, wm, hm, Resampling.bilinear)
np.save(os.path.join(PROC, 'dem_merc.npy'), dm)
km = warp(kg, prof['transform'], 'EPSG:4326', 'EPSG:3857', MB, 2048, int(round(2048 * hm / wm)), Resampling.nearest, nodata=0, dtype=np.uint8)
np.save(os.path.join(PROC, 'koppen_merc.npy'), km)
json.dump({'lonlat_bounds': WEB_LL, 'merc_bounds': MB, 'dem_shape': [hm, wm], 'kg_shape': list(km.shape)}, open(os.path.join(PROC, 'merc_grid.json'), 'w'))
rep['merc'] = {'bounds_lonlat': WEB_LL, 'shape': [hm, wm]}
json.dump(rep, open(os.path.join(PROC, 'rasters_report.json'), 'w'), indent=1, default=str)
print(json.dumps(rep, indent=1, default=str)[:1500])
