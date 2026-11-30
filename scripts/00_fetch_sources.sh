#!/usr/bin/env bash
# Télécharge les données brutes redistribuables dans data/raw/ (aucune clé, aucune API payante).
# Les empreintes SHA-256 des fichiers utilisés pour l'édition du 2026-11-30 sont dans data/raw_manifest.sha256 :
#   sha256sum -c data/raw_manifest.sha256   (un écart signale une mise à jour amont, à documenter)
set -euo pipefail
cd "$(dirname "$0")/.."
RAW=data/raw
mkdir -p $RAW/naturalearth $RAW/geonames $RAW/koppen
# Natural Earth 1:10m — dépôt nvkelso/natural-earth-vector, branche master (VERSION = 5.2.0-pre le 2026-11-30)
NE=https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master
for n in 10m_cultural/ne_10m_admin_0_countries 10m_cultural/ne_10m_admin_1_states_provinces 10m_cultural/ne_10m_admin_0_disputed_areas \
         10m_cultural/ne_10m_admin_0_boundary_lines_land 10m_cultural/ne_10m_admin_0_boundary_lines_disputed_areas \
         10m_cultural/ne_10m_admin_1_states_provinces_lines 10m_cultural/ne_10m_populated_places 10m_physical/ne_10m_rivers_lake_centerlines \
         10m_physical/ne_10m_lakes 10m_physical/ne_10m_coastline 10m_physical/ne_10m_land 10m_physical/ne_10m_minor_islands \
         10m_physical/ne_10m_geography_regions_polys 10m_physical/ne_10m_geography_regions_elevation_points 10m_physical/ne_10m_ocean \
         10m_physical/ne_10m_geography_marine_polys; do
  for e in shp shx dbf prj cpg; do
    [ -s "$RAW/naturalearth/$(basename $n).$e" ] || curl -sfL -o "$RAW/naturalearth/$(basename $n).$e" "$NE/$n.$e" || true
  done
done
# GeoNames (CC BY 4.0) via le paquet npm cities.json 1.1.66 (villes > 1 000 hab.)
( cd $RAW/geonames && [ -s cities.json-1.1.66.tgz ] || npm pack cities.json@1.1.66 >/dev/null && tar xzf cities.json-1.1.66.tgz )
# Köppen–Geiger 100″ (Rubel et al.) distribué dans la roue PyPI kgcpy 1.1.8
( cd $RAW/koppen && [ -s kgcpy-1.1.8-py3-none-any.whl ] || pip download --no-deps -q kgcpy==1.1.8 -d . )
# Copernicus DEM GLO-90 : téléchargé tuile par tuile par scripts/01_fetch_dem.py (AWS Open Data, sans compte)
sha256sum -c data/raw_manifest.sha256 --quiet && echo "empreintes conformes" || echo "ATTENTION : empreintes différentes (données amont mises à jour ?)"
