# Registre des sources et licences

Édition du 2026-11-30. Empreintes SHA-256 complètes des fichiers bruts : `data/raw_manifest.sha256` (vérification : `sha256sum -c data/raw_manifest.sha256`).

## Données géographiques et scientifiques

| Jeu de données | Version / date | Accès | Licence | Usage | Empreinte (extrait) |
|---|---|---|---|---|---|
| Natural Earth 1:10m (pays, admin-1, limites, zones contestées, côtes, terres, îles, lacs, fleuves, régions, mers, lieux habités) | dépôt nvkelso/natural-earth-vector, branche master, VERSION 5.2.0-pre, téléchargé le 2026-11-30 | https://github.com/nvkelso/natural-earth-vector | Domaine public | Fond vectoriel PDF et web, contrôle point-dans-province | countries.shp `7ce119ef6342e43c…` |
| Copernicus DEM GLO-90 (COP-DEM_GLO-90-DGED) | 3 112 tuiles COG, lues par aperçus et agrégées à 0,01° (moyenne) le 2026-11-30 | https://copernicus-dem-90m.s3.amazonaws.com/ (AWS Open Data) | Licence Copernicus DEM GLO-90 : utilisation et redistribution libres et gratuites avec mention « © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved » | Teintes hypsométriques, estompage, altitude des points | mosaïque `dem_glo90_0p01deg.tif` (dérivé, non versionné) |
| Köppen–Geiger, grille 100″ (Rubel F., Brugger K., Haslinger K., Auer I., 2017 ; période 1986–2010, à confirmer) | fichier `kmz_int_reshape.png` de la roue PyPI kgcpy 1.1.8 | https://pypi.org/project/kgcpy/ | Paquet kgcpy sous licence MIT ; la grille d’origine est publiée par ses auteurs pour usage scientifique — **licence de redistribution de la grille à confirmer** avant republication des rasters dérivés | Carte climatique, limite C dérivée, classe Köppen des points | kgcpy wheel `8c02fe07a11d2d41…` |
| GeoNames (villes > 1 000 hab.) | paquet npm cities.json 1.1.66 | https://www.npmjs.com/package/cities.json | CC BY 4.0 (GeoNames) | Coordonnées de lieux de thé (source G01) | `9465ea541a438d88…` |
| Coordonnées d’articles Wikipédia (infobox / GeoHack) | consultées le 2026-11-30 | https://fr.wikipedia.org, https://en.wikipedia.org | CC BY-SA 4.0 (texte) ; les coordonnées sont des faits cités avec l’URL de l’article | Coordonnées de lieux de thé (source G02) | — |

## Logiciels, polices et bibliothèques

| Élément | Version | Licence |
|---|---|---|
| MapLibre GL JS (auto-hébergé) | 5.24.0 | BSD-3-Clause |
| Playwright (tests) | 1.63.0 | Apache-2.0 |
| Source Sans 3 (paquet npm source-sans 3.52.0) / Source Serif 4 (source-serif 4.5.1) | voir styles/fonts | SIL Open Font License 1.1 |
| Python : geopandas, shapely, pyproj, rasterio, matplotlib, numpy, scipy, Pillow, coloraide | voir requirements.txt | BSD / MIT / PSF |

## Sources documentaires des 51 entrées

46 sources. Les sources marquées « indice (commercial) » ne fondent jamais seules une affirmation. Les citations (≤ 25 mots) sont dans `data/tea/claims.csv`.

| Id | Source | Auteur / organisme | Année | Type | Fiabilité | Accès | URL |
|---|---|---|---|---|---|---|---|
| S01 | Accord UE–Chine sur la coopération et la protection des indications géographiques, annexes III et V (doc. Conseil 8361/20) | Union européenne / Gouvernement de la RPC | 2020 | texte juridique (IG) | primaire | lu (texte des annexes) (2026-11-30) | https://data.consilium.europa.eu/doc/document/ST-8361-2020-INIT/en/pdf |
| S02 | Longjing tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Longjing_tea |
| S03 | Lu’an Melon Seed tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Guapian_tea |
| S04 | Xinyang Maojian tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Maojian_tea |
| S05 | List of Chinese teas / China famous tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/China_famous_tea |
| S06 | Junshan Yinzhen | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Junshan_Yinzhen |
| S07 | Huoshan Huangya tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Huoshan_Huangya_tea |
| S08 | Yellow tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Yellow_tea |
| S09 | Junshan Silver Needle Tea | Gouvernement municipal de Yueyang (site anglais) |  | site institutionnel | primaire (institutionnel) | lu (2026-11-30) | https://en.yueyang.gov.cn/21680/21837/21838/content_590951.html |
| S10 | Mengding Mountain Tea | China National Intellectual Property Administration |  | autorité IG | primaire (institutionnel) | lu (2026-11-30) | https://english.cnipa.gov.cn/transfer/news/localipinformation/1140975.htm |
| S11 | Jin Xuan tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Jin_Xuan_tea |
| S12 | Taiwanese tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Taiwanese_tea |
| S13 | Dongfang meiren (Oriental Beauty) | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Dongfang_meiren |
| S14 | Dong Ding tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Dong_Ding |
| S15 | Keemun | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Keemun |
| S16 | Lapsang souchong | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Souchong |
| S17 | Black tea (Hongcha) | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Hongcha |
| S18 | Baimudan tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Baimudan_tea |
| S19 | Shoumei tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Shou_Mei |
| S20 | Fermented tea (dark tea) | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Dark_tea |
| S21 | Hunan products: Anhua dark tea | Gouvernement provincial du Hunan (site anglais) |  | site institutionnel | primaire (institutionnel) | lu (2026-11-30) | https://www.enghunan.gov.cn/hneng/AboutHunan/HunanFacts/HunanProducts/202604/t20260409_33951356.html |
| S22 | Qimen liu an cha basket | Jing Tea Shop |  | commercial | indice (commercial) | lu (2026-11-30) | https://www.jingteashop.com/blogs/tea-times-with-jing/qimen-an-cha |
| S23 | Liu An Black Tea (Global Tea Hut, mars 2017) | Global Tea Hut | 2017 | revue spécialisée | secondaire | lu (2026-11-30) | https://archive.globalteahut.org/docs/pdf_articles/2017-03/2017-03-a032.pdf |
| S24 | Jasmine flower city blooms in Guangxi | China Daily (régional) | 2021 | presse | secondaire | lu (2026-11-30) | https://regional.chinadaily.com.cn/guangxi/2021-08/02/c_1033276.htm |
| S25 | Dongting (Mountain) Biluochun Tea | CNIPA | 2019 | autorité IG | primaire (institutionnel) | lu (2026-11-30) | https://english.cnipa.gov.cn/transfer/news/localipinformation/1137105.htm |
| S26 | Huangshan Maofeng | China Daily (chinaservicesinfo) | 2023 | presse | secondaire | lu (2026-11-30) | https://chinaservicesinfo.com/s/202309/13/WS65016845498ed2d7b7e9af07/huangshan-maofeng.html |
| S27 | Anji bai cha | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Anji_bai_cha |
| S28 | Enshi Yulu Tea | CNIPA | 2020 | autorité IG | primaire (institutionnel) | lu (2026-11-30) | https://english.cnipa.gov.cn/transfer/news/localipinformation/1148544.htm |
| S29 | Jasmine tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Jasmine_tea |
| S30 | National ICH: Fuzhou jasmine tea scenting technique | China Daily (chinaservicesinfo) | 2025 | presse | secondaire | lu (2026-11-30) | https://www.chinaservicesinfo.com/s/202504/03/WS67ee2ea5498eec7e1f7338cd/national-ich-fuzhou-jasmine-tea-scenting-technique.html |
| S31 | Baihao Yinzhen | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu (2026-11-30) | https://en.wikipedia.org/wiki/Baihao_Yinzhen |
| S32 | Pu’er tea | Wikipédia (en) | 2026 | encyclopédie | secondaire | lu partiellement (≈40 k caractères) (2026-11-30) | https://en.wikipedia.org/wiki/Pu%27er_tea |
| S33 | History of Dianhong Black Tea | Yunnan Exploration (voyagiste) |  | commercial | indice (commercial) | résumé seulement (2026-11-30) | https://www.yunnanexploration.com/?p=49779 |
| S34 | Dancong oolong tea registry | Jing Tea Shop |  | commercial | indice (commercial) | lu (2026-11-30) | https://www.jingteashop.com/pages/dancong-oolong-tea-registry |
| S35 | Hubei Qing Zhuan | TheTea (encyclopédie commerciale) |  | commercial | indice (commercial) | lu (2026-11-30) | https://thetea-main-en.pages.dev/article/hubei-qing-zhuan |
| S36 | Kang Zhuan | TheTea (encyclopédie commerciale) |  | commercial | indice (commercial) | lu (2026-11-30) | https://thetea-main-en.pages.dev/article/kang-zhuan |
| S40 | Impact of Storage Temperature on Green Tea Quality: Insights from Sensory Analysis and Chemical Composition. Beverages 10(2):35 | Zhao X, Yu P, Zhong N, Huang H, Zheng H | 2024 | étude expérimentale | primaire | lu (2026-11-30) | https://doi.org/10.3390/beverages10020035 |
| S41 | Metabolomics investigation of the chemical variations in white teas with different producing areas and storage durations. Food Chemistry: X 21:101127 | Chen Z, Dai W, Xiong M et al. | 2024 | étude expérimentale | primaire | lu (2026-11-30) | https://doi.org/10.1016/j.fochx.2024.101127 |
| S42 | Sensory and chemical characteristics of Tieguanyin oolong tea after roasting. Food Chemistry: X 12:100178 | Cao QQ, Fu YQ, Wang JQ et al. | 2021 | étude expérimentale | primaire | lu (2026-11-30) | https://doi.org/10.1016/j.fochx.2021.100178 |
| S43 | Characteristic Changes and Potential Markers of Flavour in Raw Pu-Erh Tea with Different Ageing Cycles. Foods 14(5):829 | Xu J, Deng X, Wu Y et al. | 2025 | étude expérimentale | primaire | lu (2026-11-30) | https://doi.org/10.3390/foods14050829 |
| S44 | Advances in the chemical composition and fermentation control of dark tea. Beverage Plant Research 6:e021 | Chen H, Li Y, Liang Y et al. | 2026 | revue | secondaire | lu (2026-11-30) | https://doi.org/10.48130/bpr-0025-0030 |
| S45 | Postharvest Quality Deterioration Mechanisms and Preservation Technologies of Tea (Camellia sinensis): A Review. Foods 15(20):3766 | Guo X | 2026 | revue | secondaire | lu partiellement (2026-11-30) | https://doi.org/10.3390/foods15203766 |
| S46 | Optimization of storage conditions for Zhenghe white tea… over one-year storage. J. Agric. Food Res. 24:102448 | Wang PF, Qin HY, Jiang YL et al. | 2025 | étude expérimentale | primaire | lu (2026-11-30) | https://doi.org/10.1016/j.jafr.2025.102448 |
| G01 | GeoNames gazetteer (extraction cities.json, paquet npm 1.1.66) | GeoNames / annexare | 2026 | gazetteer | référence géographique | téléchargé (2026-11-30) | https://www.npmjs.com/package/cities.json |
| G02 | Coordonnées publiées dans les articles Wikipédia (en) des lieux cités | Wikipédia (en) | 2026 | gazetteer secondaire | référence géographique | lu (2026-11-30) | https://en.wikipedia.org/ |
| G03 | Natural Earth 1:10m Cultural & Physical vectors v5.x | Natural Earth | 2022 | données géographiques | référence géographique | téléchargé (2026-11-30) | https://github.com/nvkelso/natural-earth-vector |

## Licences du projet

- Code (scripts, site) : MIT (`LICENSE`).
- Base de données des thés (`data/tea/`) et textes de l’atlas : CC BY 4.0 (`LICENSE-DATA.md`), sous réserve des licences des sources tierces ci-dessus.
- Données dérivées redistribuées (`web/public/data/`, `data/processed/*.geojson`) : héritent des licences de leurs sources (Natural Earth domaine public ; Copernicus avec mention ; GeoNames CC BY 4.0 ; grille Köppen : vérifier avant republication).
