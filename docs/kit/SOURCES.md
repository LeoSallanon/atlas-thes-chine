# Registre initial de ressources — à contrôler avant ingestion

Ces liens sont des pistes vérifiées au niveau documentaire le 30 novembre 2026 ; les données n'ont pas été téléchargées ni testées dans ce kit. Contrôler versions, licences, métadonnées et conditions de redistribution réelles. Enregistrer URL exacte, version, date d'accès, licence, emprise, CRS, résolution/échelle, transformations, empreinte SHA-256, attribution. Les licences du code et des données sont indépendantes.

| Ressource | URL | Rôle |
|---|---|---|
| Natural Earth 1:10m | https://www.naturalearthdata.com/downloads/10m-cultural-vectors/ | Pays, ADM1, villes, limites contestées, hydrographie (compléter vecteurs physiques) |
| Natural Earth physique | https://www.naturalearthdata.com/downloads/10m-physical-vectors/ | Fleuves, lacs, côtes |
| geoBoundaries | https://www.geoboundaries.org/ | ADM1/ADM2, métadonnées et licences par couche ; comparer à Natural Earth |
| Copernicus DEM | https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM.html | Altimétrie GLO-30/GLO-90, rééchantillonnée selon échelle |
| GEBCO | https://www.gebco.net/data-products/gridded-bathymetry-data | Alternative relief régional/bathymétrie ; attribution et conditions |
| WorldClim 2.1 | https://worldclim.org/data/worldclim21.html | Normales 1970–2000, températures/précipitations ; contrôler licence de republication |
| GloH2O / Beck et al. 2023 | https://www.gloh2o.org/koppen/ | Köppen–Geiger 1991–2020 et confiance ; DOI 10.1038/s41597-023-02549-6 |
| Qinling–Daba étude climatique | https://doi.org/10.1038/s41598-022-10819-3 | Transition climatique, pas de géométrie précise présumée |
| Relief en trois étages, CCAM | https://essd.copernicus.org/articles/13/5591/2021/ | Contexte topographique, ne pas déduire une frontière exacte de la description |
| Accord UE–Chine IG | https://ipr.mofcom.gov.cn/hwwq_2/chn_eu_gi/index.html | Origines officielles, noms et indications géographiques |
| EUR-Lex IG | https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:22020A1203(01) | Texte et annexes de l'accord |
| Étude conservation thé Zhenghe | https://www.sciencedirect.com/science/article/pii/S2666154325008191 | Exemple de preuves spécifiques aux conditions de stockage |
| Revue conservation thé | https://www.mdpi.com/2304-8158/15/20/3766 | Point de départ littérature, recouper les conclusions |
| QGIS export | https://docs.qgis.org/3.44/fr/docs/user_manual/print_layout/create_output.html | Export vectoriel et SVG |
| MapLibre skills | https://github.com/maplibre/maplibre-agent-skills | Skills tiers existants, examiner et épingler une révision avant usage |
| MapLibre GL JS | https://maplibre.org/maplibre-gl-js/docs/ | Documentation web |
| GitHub Pages | https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site | Déploiement statique |
| Claude skills | https://support.claude.com/en/articles/12512198-how-to-create-custom-skills | Installation des skills |

Rechercher également des sources primaires pour les lieux et thés : autorités chinoises et taïwanaises (service de recherche sur le thé), cahiers des charges IG, articles agronomiques, gazetteers documentés (GeoNames, OSM sous ODbL si utilisé), archives locales, institutions scientifiques. Une source commerciale peut fournir un indice, pas une preuve exclusive d'une origine ou d'une durée. Ne pas reprendre des contours Google/Baidu sans droits ; attention à GCJ-02/BD-09 et aux incohérences avec WGS84. Ne pas envoyer de données privées aux géocodeurs. Pour une diffusion en Chine continentale, vérifier séparément les exigences réglementaires de cartographie et de diffusion ; le kit ne fournit pas d'avis juridique.
