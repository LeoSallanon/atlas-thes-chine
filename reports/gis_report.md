# Rapport SIG

Édition du 2026-11-30.

## Référentiels

- Stockage : EPSG:4326 (WGS 84) pour toutes les données vectorielles et la base des lieux.
- Planche PDF : conique équivalente d’Albers `+proj=aea +lat_0=0 +lon_0=105 +lat_1=25 +lat_2=47 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs` (parallèles 25° N et 47° N, méridien 105° E). Grille raster : 1 km, emprise [-2900000.0, 1780000.0, 2520000.0, 6120000.0].
- Site web : Web Mercator (EPSG:3857) pour les rasters superposés (relief, Köppen) ; vecteurs servis en EPSG:4326.

## Couches vectorielles (Natural Earth 1:10m, découpe 64–146° E, 4–58° N)

| Couche | Entités | Géométries invalides corrigées | Note |
|---|---:|---:|---|
| countries | 38 | 0 | Natural Earth admin-0 v5.x, convention de facto (contrôle effectif) |
| provinces | 35 | 0 | Natural Earth admin-1 ; HK, Macao, Taïwan dissous au niveau entité |
| province_lines | 76 | 0 | Natural Earth admin-1 lines (Chine) |
| boundaries_land | 93 | 0 | Natural Earth admin-0 boundary lines land |
| boundaries_disputed | 22 | 0 | Natural Earth lignes de limites contestées |
| disputed_areas | 26 | 0 | Natural Earth zones contestées (administration / revendication) |
| coastline | 677 | 0 |  |
| land | 9 | 0 |  |
| minor_islands | 668 | 0 |  |
| lakes | 259 | 1 |  |
| rivers | 301 | 0 |  |
| regions_physical | 176 | 0 |  |
| peaks | 152 | 0 |  |
| marine | 51 | 0 |  |
| ne_places | 1443 | 0 |  |

## Rasters

- MNE Copernicus GLO-90 : 3 112 tuiles, mosaïque 0,01° de 8200 × 5400 px ; altitude min -154 m, max 8318 m ; part de mer (NaN) 29.7%.
- Köppen–Geiger : 2952 × 1944 px à 0.0278° ; 29 classes présentes dans l’emprise.
- Limite des climats C : contour 0,5 du masque « classe C » lissé (gaussien σ = 1,2 px sur la grille Albers 4 km), restreint à 104–122° E et 31,5–35,8° N, tronçons < 100 km écartés. Elle sert de repère à la transition Qinling–Huaihe ; ce n’est pas une ligne officielle. Exportée dans `data/processed/koppen_c_limit.geojson` et utilisée telle quelle par le site.
- Les trois grands étages topographiques ne sont pas tracés : aucune géométrie de référence n’a été trouvée ; ils se lisent dans les teintes hypsométriques.

## Contrôle des lieux de thé

- 39 lieux ponctuels contrôlés ; point situé dans la province attendue (Natural Earth admin-1) : **39 / 39**.
- Erreurs d’intégrité de la base : 0 ; avertissements : 0.

| Lieu | Province attendue | Province (NE) | Concordance | Altitude MNE 1 km (m) | Köppen |
|---|---|---|---|---:|---|
| PL01 Hangzhou (lac de l’Ouest) | Zhejiang | Zhejiang | oui | 10 | Cfa |
| PL02 Suzhou (monts Dongting, lac Tai) | Jiangsu | Jiangsu | oui | 7 | Cfa |
| PL03 Massif du Huangshan | Anhui | Anhui | oui | 1548 | Cfa |
| PL04 District de Huangshan (Taiping) | Anhui | Anhui | oui | 187 | Cfa |
| PL05 Xian de Jinzhai | Anhui | Anhui | oui | 72 | Cfa |
| PL06 Lu’an | Anhui | Anhui | oui | 74 | Cfa |
| PL07 Xinyang | Henan | Henan | oui | 85 | Cfa |
| PL08 Xian d’Anji | Zhejiang | Zhejiang | oui | 22 | Cfa |
| PL09 Ya’an (district de Mingshan, mont Mengding) | Sichuan | Sichuan | oui | 604 | Cwa |
| PL10 Enshi | Hubei | Hubei | oui | 445 | Cfa |
| PL11 Île de Junshan (lac Dongting) | Hunan | Hunan | oui | 39 | Cfa |
| PL12 Xian de Huoshan | Anhui | Anhui | oui | 612 | Cfa |
| PL13 Fuzhou | Fujian | Fujian | oui | 12 | Cfa |
| PL14 Hengzhou (ex-xian de Heng) | Guangxi | Guangxi | oui | 59 | Cwa |
| PL15 Fuding | Fujian | Fujian | oui | 13 | Cfa |
| PL16 Xian de Zhenghe (Xiongshan) | Fujian | Fujian | oui | 226 | Cfa |
| PL17 Anxi | Fujian | Fujian | oui | 51 | Cfa |
| PL18 Canton d’Alishan | Taïwan | Taïwan | oui | 1476 | Cwb |
| PL19 District de Heping (Lishan) | Taïwan | Taïwan | oui | 2182 | Cfb |
| PL20 Col de Dayuling | Taïwan | Taïwan | oui | 2669 | ET |
| PL22 Chaozhou (mont Fenghuang) | Guangdong | Guangdong | oui | 18 | Cfa |
| PL23 Xian de Fengqing | Yunnan | Yunnan | oui | 1624 | Cwb |
| PL24 Xian de Qimen | Anhui | Anhui | oui | 162 | Cfa |
| PL25 Monts Wuyi | Fujian | Fujian | oui | 1262 | Cfa |
| PL26 Yingde | Guangdong | Guangdong | oui | 29 | Cfa |
| PL27 Yichang (Yidu) | Hubei | Hubei | oui | 68 | Cwa |
| PL29 Xian d’Anhua (Dongping) | Hunan | Hunan | oui | 109 | Cfa |
| PL30 Emei (comté de Hsinchu) | Taïwan | Taïwan | oui | 130 | Cfa |
| PL31 Lugu (comté de Nantou) | Taïwan | Taïwan | oui | 377 | Cwa |
| PL32 Kunming | Yunnan | Yunnan | oui | 1897 | Cwb |
| PL35 Lincang | Yunnan | Yunnan | oui | 1472 | Cwb |
| PL36 Pu’er (Simao) | Yunnan | Yunnan | oui | 1323 | Cwa |
| PL37 Xishuangbanna | Yunnan | Yunnan | oui | 555 | Aw |
| PL33 Menghai | Yunnan | Yunnan | oui | 1171 | Cwa |
| PL38 Chibi (Puqi) | Hubei | Hubei | oui | 36 | Cfa |
| PL39 Xian de Yingjing | Sichuan | Sichuan | oui | 759 | Cwa |
| PL40 Xian de Cangwu | Guangxi | Guangxi | oui | 49 | Cfa |
| PL41 Wuzhou | Guangxi | Guangxi | oui | 72 | Cfa |
| PL42 Wufeng | Hubei | Hubei | oui | 330 | Cfa |

L’altitude est celle de la cellule de 1 km contenant le point représentatif ; elle ne décrit pas l’altitude des jardins de thé.

## Données web exportées

| Fichier | Entités | Octets |
|---|---:|---:|
| boundaries_land | 91 | 219605 |
| boundaries_disputed | 22 | 15647 |
| disputed_areas | 18 | 26799 |
| province_lines | 76 | 154392 |
| rivers | 172 | 352056 |
| lakes | 103 | 115294 |
| coastline | 677 | 442795 |
| cities | 68 | 14404 |
| province_labels | 29 | 4696 |
| tea_places |  | 23133 |
| places |  | 21943 |
| koppen_c_limit |  | 37942 |
| relief.jpg |  | 833216 |
| koppen.png |  | 92916 |
