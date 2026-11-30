#!/usr/bin/env bash
# Reconstruction complète de l'atlas (≈ 30–60 min selon le réseau, surtout le MNE).
#   ./build.sh            chaîne complète : données → base → PDF/SVG/PNG → données web → site → tests → rapports
#   ./build.sh --from-db  repart de la base (data/tea/*.csv) si data/processed est déjà présent
set -euo pipefail
cd "$(dirname "$0")"
export GDAL_CURL_CA_BUNDLE=${GDAL_CURL_CA_BUNDLE:-${CURL_CA_BUNDLE:-}}
PY=${PYTHON:-python3}
if [ "${1:-}" != "--from-db" ]; then
  scripts/00_fetch_sources.sh
  $PY scripts/01_fetch_dem.py
  $PY scripts/02_prepare_vectors.py
  $PY scripts/03_prepare_rasters.py
  $PY scripts/04_palette.py
  $PY scripts/05_cities.py
fi
$PY scripts/10_build_db.py
$PY scripts/20_render_pdf.py
$PY scripts/30_export_web_data.py
( cd web && npm ci && npm run build && npm test )
$PY scripts/40_reports.py
echo "Terminé : dist/ (PDF, SVG, PNG), web/dist/ (site), reports/"
