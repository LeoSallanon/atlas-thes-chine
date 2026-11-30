"""Constantes partagées (emprises, projections, chemins)."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw')
PROC = os.path.join(ROOT, 'data', 'processed')
TEA = os.path.join(ROOT, 'data', 'tea')
WEB = os.path.join(ROOT, 'web')
DIST = os.path.join(ROOT, 'dist')
REPORTS = os.path.join(ROOT, 'reports')
# Emprise de travail WGS84 (lon_min, lat_min, lon_max, lat_max)
BBOX = (64.0, 4.0, 146.0, 58.0)
# Projection de la planche A3 : Albers conique équivalente (proposition du cahier des charges)
ALBERS = '+proj=aea +lat_0=0 +lon_0=105 +lat_1=25 +lat_2=47 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs'
NE = os.path.join(RAW, 'naturalearth')
os.makedirs(PROC, exist_ok=True)
