# Atlas des thés de Chine — Terroirs, climat et maturation

Planche A3 imprimable et atlas web statique de **51 thés chinois**, construits à partir d’une **base canonique unique** (`data/tea/*.csv` → `data/processed/atlas.json`) et de données géographiques ouvertes réellement documentées (Natural Earth, Copernicus DEM GLO-90, Köppen–Geiger de Rubel et al., GeoNames).

La liste initiale, produite par une IA, est traitée comme une hypothèse : chaque entrée conserve son libellé et sa classe d’origine, à côté des corrections, contradictions et incertitudes documentées (`reports/tea_audit.md`). Les classes de durée sont indicatives : ni date limite, ni conseil sanitaire, ni garantie de bonification.

## Livrables

| Fichier | Contenu |
|---|---|
| `dist/atlas-thes-chine-A3.pdf` | Planche A3 paysage (420 × 297 mm), vectorielle, polices incorporées, texte sélectionnable, relief à 300 dpi |
| `dist/atlas-thes-chine-A3.svg` | Version SVG éditable (texte conservé en texte) |
| `dist/atlas-thes-chine-A3.png` | PNG 4960 × 3507 px (300 dpi) ; `-apercu.png` à 80 dpi |
| `web/` → `web/dist/` | Site statique MapLibre (recherche, filtres famille / classe d’origine ou révisée / statut, couches, fiches sourcées, tableau accessible, regroupement des marqueurs, clavier, mobile, repli sans WebGL, PDF) |
| `data/tea/` | Base des thés : `teas.csv`, `places.csv`, `tea_place.csv`, `sources.csv`, `claims.csv` (citations ≤ 25 mots) |
| `data/processed/*.geojson`, `web/public/data/` | Données géographiques dérivées redistribuables (EPSG:4326) |
| `reports/` | `tea_audit.md`, `sources_licences.md`, `gis_report.md`, `qa.md`, journaux JSON et captures |
| `.github/workflows/pages.yml` | Publication GitHub Pages (non activée : voir plus bas) |

## Reconstruire

Prérequis testés : Python 3.13 (`pip install -r requirements.txt`, GDAL fourni par les roues rasterio/pyogrio), Node 22, `curl`, `sha256sum`.

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
./build.sh              # chaîne complète (télécharge ~330 Mo, dont 3 112 tuiles du MNE)
./build.sh --from-db    # repart de la base si data/processed/ existe déjà (≈ 2 min)
```

Étapes : `scripts/00_fetch_sources.sh` (données brutes + contrôle SHA-256 via `data/raw_manifest.sha256`) → `01_fetch_dem.py` → `02_prepare_vectors.py` → `03_prepare_rasters.py` → `04_palette.py` → `05_cities.py` → `10_build_db.py` (contrôles d’intégrité et SIG) → `20_render_pdf.py` → `30_export_web_data.py` → `web/` (`npm ci && npm run build && npm test`) → `40_reports.py`.

Derrière un proxy TLS, exporter `GDAL_CURL_CA_BUNDLE` (et `CURL_CA_BUNDLE`) vers le bundle de certificats pour la lecture des COG du MNE.

Site seul (données déjà exportées dans `web/public/`) :

```bash
cd web && npm ci && npm run build && npm run serve   # http://127.0.0.1:8080/atlas-thes-chine/
npm test                                             # Playwright, bureau + mobile + sans WebGL
```

## Publier sur GitHub Pages (après accord)

Rien n’a été publié. Pour publier : créer un dépôt `atlas-thes-chine`, pousser la branche `main`, puis dans *Settings → Pages* choisir la source **GitHub Actions**. Le workflow `pages.yml` (actions épinglées par SHA, permissions `contents: read`, `pages: write`, `id-token: write`) assemble `web/dist` depuis les données versionnées, lance les tests Playwright et déploie sous `https://<compte>.github.io/atlas-thes-chine/`. Tous les chemins du site sont relatifs.

## Choix de représentation

- Projection de la planche : conique équivalente d’Albers (φ₁ 25° N, φ₂ 47° N, λ₀ 105° E, WGS 84) ; stockage en EPSG:4326 ; site en Web Mercator (distances et surfaces non comparables à la planche).
- Frontières : Natural Earth (convention de facto). Taïwan figuré comme entité distincte (administré par Taipei, revendiqué par la RPC), Hong Kong et Macao comme RAS, Aksai Chin et Arunachal Pradesh hachurés.
- Aucune aire de production n’a de contour publié exploitable : seuls des points représentatifs sont tracés, avec leur précision (cercle si ≥ 30 km). Trois entrées sans lieu ponctuel restent non cartographiées (lien régional).
- Couleur = famille, intensité + chiffre = classe de durée (1 à 6), bordure = statut de preuve ; lisible en niveaux de gris grâce au chiffre.
- Transition Qinling–Huaihe : uniquement la limite des climats C dérivée de la grille Köppen (méthode dans `reports/gis_report.md`). Les trois étages topographiques ne sont pas tracés.

## Licences

Code : MIT (`LICENSE`). Base des thés et textes : CC BY 4.0 (`LICENSE-DATA.md`). Données tierces : voir `reports/sources_licences.md`.
