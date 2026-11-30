"""Télécharge et agrège le MNE Copernicus GLO-90 (COG AWS Open Data) sur l'emprise de l'atlas.
Lecture de l'aperçu interne (overview 1/4, ~370 m) puis moyenne vers une grille 0,01° (~1,1 km).
Les tuiles océaniques absentes sont laissées à NaN (mer)."""
import os, sys, numpy as np, rasterio, concurrent.futures as cf, urllib.request, time, json
from rasterio.enums import Resampling
os.environ.setdefault('GDAL_CURL_CA_BUNDLE', '/root/.ccr/ca-bundle.crt')
os.environ.setdefault('CURL_CA_BUNDLE', '/root/.ccr/ca-bundle.crt')
os.environ['GDAL_DISABLE_READDIR_ON_OPEN'] = 'EMPTY_DIR'
os.environ['CPL_VSIL_CURL_ALLOWED_EXTENSIONS'] = '.tif'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data/raw/dem_tiles')
LON0, LON1, LAT0, LAT1 = 64, 146, 4, 58
RES = 100  # pixels par degré
BASE = 'https://copernicus-dem-90m.s3.amazonaws.com/'
lst = urllib.request.urlopen(BASE + 'tileList.txt').read().decode().split()
def parse(n):
    p = n.split('_'); lat = int(p[4][1:]) * (1 if p[4][0] == 'N' else -1); lon = int(p[6][1:]) * (1 if p[6][0] == 'E' else -1); return lat, lon
tiles = [n for n in lst if LAT0 <= parse(n)[0] < LAT1 and LON0 <= parse(n)[1] < LON1]
print(len(tiles), 'tuiles'); sys.stdout.flush()
def get(n):
    f = os.path.join(OUT, n + '.npy')
    if os.path.exists(f): return n, 'cache'
    for k in range(4):
        try:
            with rasterio.open('/vsicurl/' + BASE + n + '/' + n + '.tif') as s:
                h = s.height; w = s.width
                a = s.read(1, out_shape=(RES, RES), resampling=Resampling.average)
            np.save(f, a.astype(np.float32)); return n, 'ok'
        except Exception as e:
            err = str(e); time.sleep(3 * (k + 1))
    return n, 'ERR ' + err
done = 0
with cf.ThreadPoolExecutor(12) as ex:
    for n, st in ex.map(get, tiles):
        done += 1
        if st.startswith('ERR') or done % 100 == 0: print(done, n, st); sys.stdout.flush()
# mosaïque
W = (LON1 - LON0) * RES; H = (LAT1 - LAT0) * RES
mos = np.full((H, W), np.nan, np.float32)
for n in tiles:
    f = os.path.join(OUT, n + '.npy')
    if not os.path.exists(f): continue
    lat, lon = parse(n); a = np.load(f)
    r = (LAT1 - (lat + 1)) * RES; c = (lon - LON0) * RES
    mos[r:r + RES, c:c + RES] = a
from rasterio.transform import from_origin
prof = dict(driver='GTiff', height=H, width=W, count=1, dtype='float32', crs='EPSG:4326',
            transform=from_origin(LON0, LAT1, 1 / RES, 1 / RES), nodata=np.nan, compress='deflate', predictor=3, tiled=True)
os.makedirs(os.path.join(ROOT, 'data/processed'), exist_ok=True)
with rasterio.open(os.path.join(ROOT, 'data/processed/dem_glo90_0p01deg.tif'), 'w', **prof) as d:
    d.write(mos, 1)
json.dump({'tiles_requested': len(tiles), 'tiles_cached': len(os.listdir(OUT)), 'extent': [LON0, LAT0, LON1, LAT1], 'res_deg': 1 / RES,
           'source': BASE, 'product': 'Copernicus DEM GLO-90 (COP-DEM_GLO-90-DGED), COG AWS Open Data', 'method': 'overview read + average resampling to 0.01 deg'},
          open(os.path.join(ROOT, 'data/processed/dem_glo90_0p01deg.json'), 'w'), indent=1)
print('mosaic ok')
