# Audit des 51 entrées de la liste fournie

Édition du 2026-11-30. Généré par `scripts/40_reports.py` à partir de `data/tea/*.csv` (base canonique, aussi utilisée par la planche PDF et le site).

## Méthode

- La liste d’origine (produite par IA) est conservée telle quelle dans les champs `original_*` : libellé, classe de durée (1 à 6), texte et région. Elle est traitée comme une hypothèse de travail.
- Chaque entrée a été confrontée à des sources consultées le 2026-11-30 (texte juridique des IG UE–Chine, autorités IG, encyclopédies, presse, études de conservation). Les extraits retenus sont des citations courtes (≤ 25 mots) consignées dans `data/tea/claims.csv`, avec le niveau de soutien (étaye, partiel, indice, contredit, non retenu).
- La **classe révisée** n’est renseignée que lorsqu’une source la soutient ; sinon elle reste vide (« non établie »). La planche et le site affichent la classe d’origine, codée par le statut de preuve (bordure).
- Les sources commerciales sont étiquetées « indice (commercial) » et ne suffisent jamais seules à établir une origine ou une durée.
- Localisation : point uniquement quand un lieu nommé a des coordonnées sourcées (GeoNames via cities.json, coordonnées d’articles Wikipédia) ; la précision spatiale (km) est indiquée. Aucune aire de production n’a de contour publié exploitable : aucune n’est dessinée.

## Synthèse

- Statut de la durée : non documenté = 27, indicatif = 19, contesté = 5.
- Classe révisée établie : 9 / 51 (thés verts, pour lesquels les études de conservation soutiennent une consommation dans l’année).
- Confiance sur l’origine : haute = 24, moyenne = 19, faible = 5, non vérifiée = 3.
- Localisation : point = 48, région seulement = 3 ; 61 couples thé × lieu ponctuels cartographiés.
- Affirmations « quasi illimité » et « pic à 15–30 ans » : **non démontrées** par les études consultées (les séries publiées couvrent 0 à 16 ans pour le thé blanc, 1 à 10 ans pour le pu’er cru). « Quasi illimité » n’est cité qu’entre guillemets, comme texte d’origine.
- Aucune classe n’est un conseil de sécurité alimentaire, une date limite ni une garantie de bonification.

## Corrections et contradictions notables

- **14. Thé au jasmin de Hengzhou (ex-xian de Heng)** — Libellé « Heng » normalisé en Hengzhou (ex-xian de Heng).
- **21. Jin Xuan (cultivar TTES n° 12)** — Distinction cultivar / lieu introduite.
- **47. Liu An (Qimen An Cha), thé en panier** — Origine précisée : Qimen (production) ≠ Lu’an (nom).
- **21. Jin Xuan (cultivar TTES n° 12)** — contredit : Contradiction : cultivé en altitude (S11) / peu adapté à la haute montagne (S12) (Wikipedia – Jin Xuan).
- **41. Qing Zhuan (brique verte du Hubei)** — non retenu : Potentiel « pratiquement illimité » (affirmation commerciale non démontrée) (TheTea – Hubei Qing Zhuan).
- **49. Pu’er sheng (cru) de vieux arbres** — non retenu : Vieillissement « jusqu’à plusieurs décennies » présenté comme une croyance (Wikipedia – Pu’er tea).
- **15. Baihao Yinzhen (jeune)** — durée contestée : Thés blancs : pour Zhenghe, changements sensoriels faibles de 3 à 6 mois, plus marqués de 6 à 12 mois ; conditions recommandées 25 °C / 40 % HR (S46). La même famille est aussi vieillie (entrées 43–45) : la classe « 1–2 ans » décrit un choix de consommation, pas une limite.
- **16. Bai Mudan (jeune)** — durée contestée : Thés blancs : pour Zhenghe, changements sensoriels faibles de 3 à 6 mois, plus marqués de 6 à 12 mois ; conditions recommandées 25 °C / 40 % HR (S46). La même famille est aussi vieillie (entrées 43–45) : la classe « 1–2 ans » décrit un choix de consommation, pas une limite.
- **43. Shoumei vieilli** — durée contestée : Bai Mudan stocké 15–16 ans : baisse des catéchines (EGCG −74 à −86 %), profil plus doux (S41) ; aucun « pic » démontré ; conditions de stockage non décrites.
- **44. Bai Mudan vieilli** — durée contestée : Bai Mudan stocké 15–16 ans : baisse des catéchines (EGCG −74 à −86 %), profil plus doux (S41) ; aucun « pic » démontré ; conditions de stockage non décrites.
- **45. Gong Mei vieilli** — durée contestée : Bai Mudan stocké 15–16 ans : baisse des catéchines (EGCG −74 à −86 %), profil plus doux (S41) ; aucun « pic » démontré ; conditions de stockage non décrites.

## Tableau de synthèse

| N° | Liste d’origine | Nom normalisé | Famille | Classe d’origine | Classe révisée | Statut durée | Confiance origine | Lieux (précision) |
|---:|---|---|---|---|---|---|---|---|
| 1 | Longjing | Longjing (Xihu Longjing) | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | moyenne | Hangzhou (lac de l’Ouest) (±10 km) |
| 2 | Biluochun | Biluochun du mont Dongting | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | haute | Suzhou (monts Dongting, lac Tai) (±50 km) |
| 3 | Huangshan Maofeng | Huangshan Maofeng | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | moyenne | Massif du Huangshan (±15 km) |
| 4 | Taiping Houkui | Taiping Houkui | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | faible | District de Huangshan (Taiping) (±20 km) |
| 5 | Lu'an Guapian | Lu’an Guapian | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | haute | Lu’an (±10 km); Xian de Jinzhai (±25 km); Xian de Huoshan (±20 km) |
| 6 | Xinyang Maojian | Xinyang Maojian | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | haute | Xinyang (±20 km) |
| 7 | Anji Baicha | Anji Baicha | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | haute | Xian d’Anji (±20 km) |
| 8 | Mengding Ganlu | Mengding Ganlu | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | moyenne | Ya’an (district de Mingshan, mont Mengding) (±30 km) |
| 9 | Enshi Yulu | Enshi Yulu | Thés verts | 1 (6–12 mois) | 1 (6–12 mois) | indicatif | haute | Enshi (±20 km) |
| 10 | Junshan Yinzhen | Junshan Yinzhen | Thés jaunes | 1 (6–12 mois) | non établie | non documenté | haute | Île de Junshan (lac Dongting) (±2 km) |
| 11 | Mengding Huangya | Mengding Huangya | Thés jaunes | 1 (6–12 mois) | non établie | non documenté | moyenne | Ya’an (district de Mingshan, mont Mengding) (±30 km) |
| 12 | Huoshan Huangya | Huoshan Huangya | Thés jaunes | 1 (6–12 mois) | non établie | non documenté | haute | Xian de Huoshan (±20 km) |
| 13 | Verts parfumés au jasmin : Fuzhou | Thé au jasmin de Fuzhou | Thés verts (jasmin) | 1 (6–12 mois) | non établie | non documenté | haute | Fuzhou (±15 km) |
| 14 | Verts parfumés au jasmin : Heng | Thé au jasmin de Hengzhou (ex-xian de Heng) | Thés verts (jasmin) | 1 (6–12 mois) | non établie | non documenté | haute | Hengzhou (ex-xian de Heng) (±15 km) |
| 15 | Baihao Yinzhen | Baihao Yinzhen (jeune) | Thés blancs | 2 (1–2 ans) | non établie | contesté | haute | Fuding (±20 km); Xian de Zhenghe (Xiongshan) (±20 km) |
| 16 | Bai Mudan | Bai Mudan (jeune) | Thés blancs | 2 (1–2 ans) | non établie | contesté | moyenne | Fuding (±20 km); Xian de Zhenghe (Xiongshan) (±20 km) |
| 17 | Tie Guan Yin qingxiang | Tieguanyin d’Anxi, style qingxiang (peu torréfié) | Oolongs (wulong) | 2 (1–2 ans) | non établie | non documenté | haute | Anxi (±20 km) |
| 18 | Alishan | Oolong de haute montagne d’Alishan | Oolongs (wulong) | 2 (1–2 ans) | non établie | non documenté | moyenne | Canton d’Alishan (±15 km) |
| 19 | Lishan | Oolong de Lishan | Oolongs (wulong) | 2 (1–2 ans) | non établie | non documenté | faible | District de Heping (Lishan) (±25 km) |
| 20 | Dayuling | Oolong de Dayuling | Oolongs (wulong) | 2 (1–2 ans) | non établie | non documenté | moyenne | Col de Dayuling (±5 km) |
| 21 | Jin Xuan | Jin Xuan (cultivar TTES n° 12) | Oolongs (wulong) | 2 (1–2 ans) | non établie | non documenté | haute | Taïwan (île) (région, non cartographié) |
| 22 | Dancong Mi Lan Xiang | Fenghuang Dancong « Mi Lan Xiang » | Oolongs (wulong) | 2 (1–2 ans) | non établie | non documenté | moyenne | Chaozhou (mont Fenghuang) (±35 km) |
| 23 | Dancong Ya Shi Xiang | Fenghuang Dancong « Ya Shi Xiang » (Yinhua Xiang) | Oolongs (wulong) | 2 (1–2 ans) | non établie | non documenté | moyenne | Chaozhou (mont Fenghuang) (±35 km) |
| 24 | Dian Hong | Dian Hong | Thés rouges (hong cha) | 3 (2–5 ans) | non établie | indicatif | faible | Xian de Fengqing (±25 km) |
| 25 | Keemun | Keemun (Qimen hongcha) | Thés rouges (hong cha) | 3 (2–5 ans) | non établie | indicatif | haute | Xian de Qimen (±25 km) |
| 26 | Zhengshan Xiaozhong / Lapsang Souchong | Zhengshan Xiaozhong (Lapsang souchong) | Thés rouges (hong cha) | 3 (2–5 ans) | non établie | indicatif | haute | Monts Wuyi (±25 km) |
| 27 | Jin Jun Mei | Jin Jun Mei | Thés rouges (hong cha) | 3 (2–5 ans) | non établie | indicatif | non vérifiée | Monts Wuyi (±25 km) |
| 28 | Ying Hong 9 | Ying Hong n° 9 (Yingde) | Thés rouges (hong cha) | 3 (2–5 ans) | non établie | indicatif | moyenne | Yingde (±15 km) |
| 29 | Yichang Hong | Yi Hong (Yichang / Yidu) | Thés rouges (hong cha) | 3 (2–5 ans) | non établie | indicatif | moyenne | Yichang (Yidu) (±40 km) |
| 30 | Hunan Hong | Hunan Hong (Huhong) | Thés rouges (hong cha) | 3 (2–5 ans) | non établie | indicatif | non vérifiée | Hunan (région, non cartographié) |
| 31 | Bai Hao (Oriental Beauty) | Dongfang Meiren / Oriental Beauty (Bai Hao) | Oolongs (wulong) | 3 (2–5 ans) | non établie | non documenté | haute | Emei (comté de Hsinchu) (±8 km) |
| 32 | Tie Guan Yin traditionnel torréfié | Tieguanyin traditionnel torréfié | Oolongs (wulong) | 3 (2–5 ans) | non établie | non documenté | haute | Anxi (±20 km) |
| 33 | Da Hong Pao | Da Hong Pao (yancha) | Oolongs (wulong) | 4 (5–15 ans) | non établie | non documenté | haute | Monts Wuyi (±25 km) |
| 34 | Rou Gui | Rou Gui (yancha) | Oolongs (wulong) | 4 (5–15 ans) | non établie | non documenté | moyenne | Monts Wuyi (±25 km) |
| 35 | Shui Xian | Shui Xian (yancha) | Oolongs (wulong) | 4 (5–15 ans) | non établie | non documenté | faible | Monts Wuyi (±25 km) |
| 36 | Dong Ding | Dong Ding (Lugu) | Oolongs (wulong) | 4 (5–15 ans) | non établie | non documenté | haute | Lugu (comté de Nantou) (±8 km) |
| 37 | Shou puerh | Pu’er shu (mûr) | Pu’er shu (mûr) | 4 (5–15 ans) | non établie | indicatif | haute | Kunming (±10 km); Yunnan (région, non cartographié) |
| 38 | Fu Zhuan | Fu Zhuan d’Anhua | Hei cha (hors pu’er) | 4 (5–15 ans) | non établie | non documenté | haute | Xian d’Anhua (Dongping) (±30 km) |
| 39 | Tian Jian | Tian Jian d’Anhua | Hei cha (hors pu’er) | 4 (5–15 ans) | non établie | non documenté | haute | Xian d’Anhua (Dongping) (±30 km) |
| 40 | Qian Liang (jeune) | Qian Liang d’Anhua (jeune) | Hei cha (hors pu’er) | 4 (5–15 ans) | non établie | non documenté | haute | Xian d’Anhua (Dongping) (±30 km) |
| 41 | Qing Zhuan | Qing Zhuan (brique verte du Hubei) | Hei cha (hors pu’er) | 4 (5–15 ans) | non établie | non documenté | moyenne | Chibi (Puqi) (±20 km) |
| 42 | Kang Zhuan et thés tibétains | Kang Zhuan et thé tibétain (zang cha) de Ya’an | Hei cha (hors pu’er) | 4 (5–15 ans) | non établie | indicatif | moyenne | Ya’an (district de Mingshan, mont Mengding) (±30 km); Xian de Yingjing (±20 km) |
| 43 | Blancs vieillis en galette : Shoumei | Shoumei vieilli | Thés blancs | 5 (15–30 ans) | non établie | contesté | moyenne | Fuding (±20 km); Xian de Zhenghe (Xiongshan) (±20 km) |
| 44 | Blancs vieillis en galette : Bai Mudan | Bai Mudan vieilli | Thés blancs | 5 (15–30 ans) | non établie | contesté | moyenne | Fuding (±20 km); Xian de Zhenghe (Xiongshan) (±20 km) |
| 45 | Blancs vieillis en galette : Gong Mei | Gong Mei vieilli | Thés blancs | 5 (15–30 ans) | non établie | contesté | non vérifiée | Fuding (±20 km); Xian de Zhenghe (Xiongshan) (±20 km) |
| 46 | Liu Bao | Liu Bao | Hei cha (hors pu’er) | 5 (15–30 ans) | non établie | non documenté | moyenne | Xian de Cangwu (±60 km); Wuzhou (±15 km) |
| 47 | Liu An | Liu An (Qimen An Cha), thé en panier | Hei cha (hors pu’er) | 5 (15–30 ans) | non établie | indicatif | moyenne | Xian de Qimen (±25 km); Lu’an (±10 km) |
| 48 | Oolongs vieillis, retorréfiés | Oolongs vieillis et retorréfiés | Oolongs (wulong) | 5 (15–30 ans) | non établie | non documenté | faible | Taïwan (île) (région, non cartographié); Fujian (région, non cartographié) |
| 49 | Sheng puerh de vieux arbres | Pu’er sheng (cru) de vieux arbres | Pu’er sheng (cru) | 6 (> 30 ans) | non établie | non documenté | haute | Xishuangbanna (±60 km); Lincang (±40 km); Pu’er (Simao) (±40 km) |
| 50 | Hei cha anciens : Qian Liang | Qian Liang d’Anhua (ancien) | Hei cha (hors pu’er) | 6 (> 30 ans) | non établie | non documenté | haute | Xian d’Anhua (Dongping) (±30 km) |
| 51 | Liu Bao d'avant les années 1990 | Liu Bao d’avant 1990 (lots anciens) | Hei cha (hors pu’er) | 6 (> 30 ans) | non établie | non documenté | moyenne | Xian de Cangwu (±60 km); Wuzhou (±15 km) |

## Fiches détaillées

### 1. Longjing (Xihu Longjing) — 龙井茶 (Lóngjǐng)

- Liste d’origine : « Longjing », classe 1, texte « À boire dans les 6 à 12 mois », région « Zhejiang ».
- Normalisation : famille Thés verts ; procédé : vert torréfié à la poêle ; nature : produit ; alias : Dragon Well; West Lake Longjing.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance moyenne ; sources : S02. Origine traditionnelle autour du village de Longjing, lac de l’Ouest, Hangzhou ; l’appellation « West Lake Longjing » est limitée à une aire de 168 km² (S02). Contour de l’aire non disponible : point représentatif.
- Lieu « Hangzhou (lac de l’Ouest) » (origine traditionnelle) : 30.2936 N, 120.1614 E, précision ≈ 10 km, source G01 (GeoNames « Hangzhou », admin2 3301). Contrôle : province NE = Zhejiang, MNE ≈ 10 m, Köppen Cfa.
  - [C001] origine — Longjing : village de Longjing près du lac de l’Ouest, Hangzhou — « It is traditionally produced in the area surrounding Longjing Village near West Lake in the city of Hangzhou » (S02, étaye, confiance moyenne)
  - [C002] origine — Aire « West Lake Longjing » limitée à 168 km² — « only tea grown within the 168-square-kilometer region may be labeled 'West Lake Longjing.' » (S02, étaye, confiance moyenne)
  - [C057] conservation — Thé vert : qualité mieux préservée à −20 °C qu’à 25 °C ou 40 °C après 12 mois — « tea samples stored at −20 °C retained their emerald green colour, tender aroma, and refreshing taste » (S40, partiel, confiance moyenne)
  - [C058] conservation — Thé vert : perte de saveur en général sous un an (encyclopédique) — « While green tea usually loses its flavour within a year, black tea retains its flavour for several years. » (S17, partiel, confiance faible)

### 2. Biluochun du mont Dongting — 洞庭(山)碧螺春茶 (Bìluóchūn)

- Liste d’origine : « Biluochun », classe 1, texte « À boire dans les 6 à 12 mois », région « Jiangsu ».
- Normalisation : famille Thés verts ; procédé : vert roulé ; nature : produit (IG) ; alias : Pi Lo Chun.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance haute ; sources : S25;S01. Produit dans les monts Dongting au bord du lac Tai, Suzhou (S25) ; IG inscrite à l’annexe V de l’accord UE–Chine (S01).
- Lieu « Suzhou (monts Dongting, lac Tai) » (origine (aire IG)) : 31.3041 N, 120.5954 E, précision ≈ 50 km, source G01 (GeoNames « Suzhou », admin2 3205). Contrôle : province NE = Jiangsu, MNE ≈ 7 m, Köppen Cfa.
  - [C003] origine — Biluochun : monts Dongting, lac Tai, Suzhou — « produced in Dongting Mountain by Taihu Lake in Suzhou City of Jiangsu Province » (S25, étaye, confiance haute)
  - [C004] origine — IG Dongting (shan) Biluochun cha – annexe V — « 洞庭(山)碧螺春茶 Dongting Mountain Biluochun Tea » (S01, étaye, confiance haute)

### 3. Huangshan Maofeng — 黄山毛峰茶 (Huángshān Máofēng)

- Liste d’origine : « Huangshan Maofeng », classe 1, texte « À boire dans les 6 à 12 mois », région « Anhui ».
- Normalisation : famille Thés verts ; procédé : vert ; nature : produit (IG) ; alias : Yellow Mountain Fur Peak.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance moyenne ; sources : S26;S01. Matière première issue de la région du Huangshan ; Fuxi souvent tenu pour berceau (S26) ; IG annexe V (S01).
- Lieu « Massif du Huangshan » (origine) : 30.1250 N, 118.1667 E, précision ≈ 15 km, source G02 (https://en.wikipedia.org/wiki/Huangshan). Contrôle : province NE = Anhui, MNE ≈ 1548 m, Köppen Cfa.
  - [C005] origine — Huangshan Maofeng : feuille issue de la région — « the tea can be only labeled as Huangshan Maofeng when its raw leaves are produced in the region » (S26, étaye, confiance moyenne)

### 4. Taiping Houkui — 太平猴魁茶 (Tàipíng Hóukuí)

- Liste d’origine : « Taiping Houkui », classe 1, texte « À boire dans les 6 à 12 mois », région « Anhui ».
- Normalisation : famille Thés verts ; procédé : vert ; nature : produit (IG).
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance faible ; sources : S01. IG « Taiping Hou Kui » (annexe V, S01). Localisation dans le district de Huangshan (ancien xian de Taiping) non confirmée par une source lue : à vérifier.
- Lieu « District de Huangshan (Taiping) » (origine présumée (à vérifier)) : 30.2729 N, 118.1416 E, précision ≈ 20 km, source G02 (https://en.wikipedia.org/wiki/Huangshan_District). Contrôle : province NE = Anhui, MNE ≈ 187 m, Köppen Cfa.
  - [C006] origine — IG Taiping Hou Kui – annexe V (sans localisation infra-provinciale lue) — « 太平猴魁茶 Taiping Hou Kui Tea » (S01, partiel, confiance faible)

### 5. Lu’an Guapian — 六安瓜片 (Lù’ān Guāpiàn)

- Liste d’origine : « Lu'an Guapian », classe 1, texte « À boire dans les 6 à 12 mois », région « Anhui ».
- Normalisation : famille Thés verts ; procédé : vert « cuit » (baked) ; nervure retirée ; nature : produit (IG) ; alias : Melon Seed.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance haute ; sources : S03;S23;S01. Ville de Lu’an (S03) ; xian de Lu’an, Jinzhai et Huoshan, mont Qiyun à Jinzhai (S23) ; IG annexe III (S01).
- Lieu « Lu’an » (origine (nom, ville)) : 31.7356 N, 116.5169 E, précision ≈ 10 km, source G01 (GeoNames « Lu’an », admin2 3415). Contrôle : province NE = Anhui, MNE ≈ 74 m, Köppen Cfa.
- Lieu « Xian de Jinzhai » (production (mont Qiyun)) : 31.7270 N, 115.9340 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Jinzhai_County). Contrôle : province NE = Anhui, MNE ≈ 72 m, Köppen Cfa.
- Lieu « Xian de Huoshan » (production) : 31.2670 N, 116.2670 E, précision ≈ 20 km, source G02 (https://en.wikipedia.org/wiki/Huoshan_County). Contrôle : province NE = Anhui, MNE ≈ 612 m, Köppen Cfa.
  - [C007] origine — Lu’an Guapian : ville de Lu’an — « is a green tea from Lu'an City, Anhui Province, China » (S03, étaye, confiance haute)
  - [C008] origine — Produit dans les xian de Lu’an, Jinzhai et Huoshan — « produced in three counties of Anhui Province: Lu'an, Jinzhai and Huoshan counties. » (S23, étaye, confiance moyenne)

### 6. Xinyang Maojian — 信阳毛尖 (Xìnyáng Máojiān)

- Liste d’origine : « Xinyang Maojian », classe 1, texte « À boire dans les 6 à 12 mois », région « Henan ».
- Normalisation : famille Thés verts ; procédé : vert ; nature : produit ; alias : Yu Maofeng.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance haute ; sources : S04. Xinyang (Henan), monts Cheyun, Jiyun, Tianyun, 500–800 m (S04).
- Lieu « Xinyang » (origine) : 32.1228 N, 114.0656 E, précision ≈ 20 km, source G01 (GeoNames « Xinyang », admin2 4107). Contrôle : province NE = Henan, MNE ≈ 85 m, Köppen Cfa.
  - [C009] origine — Xinyang Maojian : Xinyang, Henan, 500–800 m — « is a green tea produced in Xinyang, Henan » (S04, étaye, confiance haute)

### 7. Anji Baicha — 安吉白茶 (Ānjí Báichá)

- Liste d’origine : « Anji Baicha », classe 1, texte « À boire dans les 6 à 12 mois », région « Zhejiang ».
- Normalisation : famille Thés verts ; procédé : vert (malgré son nom) ; nature : produit (IG) issu d’un cultivar albinos ; alias : Anji White Tea.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance haute ; sources : S27;S01. Originaire du xian d’Anji, aussi produit à Changxing (S27) ; cultivar découvert en 1982 (S27) ; IG annexe III (S01). Thé vert, pas un thé blanc.
- Lieu « Xian d’Anji » (origine) : 30.6300 N, 119.6714 E, précision ≈ 20 km, source G02 (https://en.wikipedia.org/wiki/Anji_County). Contrôle : province NE = Zhejiang, MNE ≈ 22 m, Köppen Cfa.
  - [C010] origine — Anji Baicha : xian d’Anji ; cultivar découvert en 1982 — « originally produced in Anji County, Zhejiang Province, China » (S27, étaye, confiance haute)
  - [C011] famille — Anji Baicha est un thé vert — « Anji bai cha— green » (S05, étaye, confiance haute)

### 8. Mengding Ganlu —  (Méngdǐng Gānlù)

- Liste d’origine : « Mengding Ganlu », classe 1, texte « À boire dans les 6 à 12 mois », région « Sichuan ».
- Normalisation : famille Thés verts ; procédé : vert ; nature : produit ; alias : Sweet Dew.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance moyenne ; sources : S10;S01. « Mengding Mountain Tea » produit dans le district de Mingshan, Ya’an (S10) ; IG « Mengdingshan cha » annexe V (S01). Fiche propre à Ganlu non lue.
- Lieu « Ya’an (district de Mingshan, mont Mengding) » (origine (district de Mingshan)) : 29.9852 N, 102.9990 E, précision ≈ 30 km, source G01 (GeoNames « Ya’an », admin2 5118). Contrôle : province NE = Sichuan, MNE ≈ 604 m, Köppen Cwa.
  - [C012] origine — Thé du mont Mengding : district de Mingshan, Ya’an — « Mengding Mountain Tea is produced in Mingshan District of Ya'an City, Sichuan Province. » (S10, étaye, confiance haute)

### 9. Enshi Yulu —  (Ēnshī Yùlù)

- Liste d’origine : « Enshi Yulu », classe 1, texte « À boire dans les 6 à 12 mois », région « Hubei ».
- Normalisation : famille Thés verts ; procédé : vert étuvé à la vapeur ; nature : produit (IG) ; alias : Jade Dew.
- Durée : statut **indicatif** ; classe révisée : 1 ; Indicatif : la qualité des thés verts se dégrade avec le stockage ; à −20 °C en sachet aluminium la qualité est mieux conservée après 12 mois (S40) ; acides aminés en baisse marquée dès les six premiers mois sans précaution (S45). Sources : S40;S45;S17.
- Origine : confiance haute ; sources : S28. Aire de protection : ville d’Enshi ; thé vert en aiguilles, fixé à la vapeur ; variété locale « Entai Zao » (S28).
- Lieu « Enshi » (aire IG) : 30.3000 N, 109.4833 E, précision ≈ 20 km, source G01 (GeoNames « Enshi », admin2 4228). Contrôle : province NE = Hubei, MNE ≈ 445 m, Köppen Cfa.
  - [C013] origine — Aire IG Enshi Yulu : ville d’Enshi — « The scope of the Enshi Yulu protection area is Enshi City of Hubei Province. » (S28, étaye, confiance haute)
  - [C014] procédé — Thé vert fixé à la vapeur — « a kind of steamed needle shaped green tea » (S28, étaye, confiance haute)

### 10. Junshan Yinzhen — 君山银针 (Jūnshān Yínzhēn)

- Liste d’origine : « Junshan Yinzhen », classe 1, texte « À boire dans les 6 à 12 mois », région « Hunan ».
- Normalisation : famille Thés jaunes ; procédé : jaune (étouffement men huang) ; nature : produit ; alias : Silver Needle of Junshan.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance haute ; sources : S06;S09;S08. Île de Junshan, lac Dongting, Yueyang (S06, S09). Une version verte est aussi produite sur l’île (S09).
- Lieu « Île de Junshan (lac Dongting) » (origine) : 29.3550 N, 113.0025 E, précision ≈ 2 km, source G02 (https://en.wikipedia.org/wiki/Junshan_Island). Contrôle : province NE = Hunan, MNE ≈ 39 m, Köppen Cfa.
  - [C015] origine — Junshan Yinzhen : île de Junshan — « is a yellow tea from Junshan Island of the Hunan Province in China » (S06, étaye, confiance haute)
  - [C016] origine — Île au milieu du lac Dongting — « located in the middle part of Dongting Lake » (S09, étaye, confiance haute)

### 11. Mengding Huangya — 蒙頂黃芽 (Méngdǐng Huángyá)

- Liste d’origine : « Mengding Huangya », classe 1, texte « À boire dans les 6 à 12 mois », région « Sichuan ».
- Normalisation : famille Thés jaunes ; procédé : jaune ; nature : produit.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance moyenne ; sources : S08;S10. Mont Meng, Ya’an (S08) ; district de Mingshan (S10).
- Lieu « Ya’an (district de Mingshan, mont Mengding) » (origine (mont Meng)) : 29.9852 N, 102.9990 E, précision ≈ 30 km, source G01 (GeoNames « Ya’an », admin2 5118). Contrôle : province NE = Sichuan, MNE ≈ 604 m, Köppen Cwa.
  - [C017] origine — Mengding Huangya : mont Meng, Ya’an — « Meng Ding Huangya (蒙頂黃芽): from Mt. Meng, Ya'an, Sichuan Province » (S08, étaye, confiance moyenne)

### 12. Huoshan Huangya — 霍山黄芽 (Huòshān Huángyá)

- Liste d’origine : « Huoshan Huangya », classe 1, texte « À boire dans les 6 à 12 mois », région « Anhui ».
- Normalisation : famille Thés jaunes ; procédé : jaune ; nature : produit (IG).
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance haute ; sources : S07;S01. Xian de Huoshan (S07) ; IG annexe III (S01).
- Lieu « Xian de Huoshan » (origine) : 31.2670 N, 116.2670 E, précision ≈ 20 km, source G02 (https://en.wikipedia.org/wiki/Huoshan_County). Contrôle : province NE = Anhui, MNE ≈ 612 m, Köppen Cfa.
  - [C018] origine — Huoshan Huangya : xian de Huoshan — « is a yellow tea from Huoshan County of Anhui Province in China » (S07, étaye, confiance haute)

### 13. Thé au jasmin de Fuzhou — 福州茉莉花茶 (Fúzhōu mòlìhuā chá)

- Liste d’origine : « Verts parfumés au jasmin : Fuzhou », classe 1, texte « À boire dans les 6 à 12 mois », région « Fujian ».
- Normalisation : famille Thés verts, parfumé (jasmin) ; procédé : thé de base vert parfumé aux fleurs de Jasminum sambac ; nature : produit (IG) parfumé ; alias : jasmine tea; xiang pian 香片.
- Durée : statut **non documenté** ; classe révisée : non établie ; Une fois ouvert, à consommer en quelques mois (S29) ; aucune étude de conservation lue. Sources : S29.
- Origine : confiance haute ; sources : S29;S30;S01. Fuzhou, berceau du procédé de parfumage (S29) ; patrimoine immatériel national (S30) ; IG annexe III (S01). Le lieu de parfumage peut différer de l’origine de la feuille.
- Lieu « Fuzhou » (parfumage / origine du procédé) : 26.0614 N, 119.3061 E, précision ≈ 15 km, source G01 (GeoNames « Fuzhou », admin2 3501). Contrôle : province NE = Fujian, MNE ≈ 12 m, Köppen Cfa.
  - [C019] origine — Fuzhou, ville majeure et origine du procédé du thé au jasmin — « is regarded as the origin of the jasmine tea production process. » (S29, étaye, confiance haute)
  - [C020] conservation — Thé au jasmin à consommer quelques mois après ouverture — « should be consumed within a few months of opening the container » (S29, partiel, confiance faible)

### 14. Thé au jasmin de Hengzhou (ex-xian de Heng) — 横县茉莉花茶 (Héngzhōu mòlìhuā chá)

- Liste d’origine : « Verts parfumés au jasmin : Heng », classe 1, texte « À boire dans les 6 à 12 mois », région « Guangxi ».
- Normalisation : famille Thés verts, parfumé (jasmin) ; procédé : thé de base vert parfumé au jasmin ; nature : produit (IG) parfumé ; alias : Hengxian jasmine.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance haute ; sources : S01;S24. IG « Hengxian Mo Li Hua Cha » annexe III (S01) ; xian de Heng renommé Hengzhou en 2021, ~80 % des fleurs de jasmin chinoises (S24).
- Corrections : Libellé « Heng » normalisé en Hengzhou (ex-xian de Heng).
- Lieu « Hengzhou (ex-xian de Heng) » (parfumage / fleurs) : 22.6831 N, 109.2571 E, précision ≈ 15 km, source G01 (GeoNames « Heng », admin2 4501 ; concordant avec Wikipédia Hengzhou,_Guangxi (22.6799, 109.2614)). Contrôle : province NE = Guangxi, MNE ≈ 59 m, Köppen Cwa.
  - [C021] origine — IG Hengxian Mo Li Hua Cha – annexe III — « 横县茉莉花茶 Hengxian Mo Li Hua Cha » (S01, étaye, confiance haute)
  - [C022] toponymie — Xian de Heng renommé Hengzhou (2021) — « Hengxian county was officially named Hengzhou city on July 29. » (S24, étaye, confiance haute)

### 15. Baihao Yinzhen (jeune) — 白毫银针 (Báiháo Yínzhēn)

- Liste d’origine : « Baihao Yinzhen », classe 2, texte « De 1 à 2 ans », région « Fujian ».
- Normalisation : famille Thés blancs ; procédé : blanc (bourgeons) ; nature : produit ; alias : Silver Needle.
- Durée : statut **contesté** ; classe révisée : non établie ; Thés blancs : pour Zhenghe, changements sensoriels faibles de 3 à 6 mois, plus marqués de 6 à 12 mois ; conditions recommandées 25 °C / 40 % HR (S46). La même famille est aussi vieillie (entrées 43–45) : la classe « 1–2 ans » décrit un choix de consommation, pas une limite. Sources : S46;S41.
- Origine : confiance haute ; sources : S31;S01. Fuding et Zhenghe, producteurs majeurs et historiques ; cultivars Fuding Da Bai et Zhenghe Da Bai (S31) ; IG Fuding Bai Cha (annexe III) et Zhenghe Bai Cha (annexe V) (S01).
- Lieu « Fuding » (origine) : 27.3273 N, 120.2140 E, précision ≈ 20 km, source G01 (GeoNames « Fuding », admin2 3509). Contrôle : province NE = Fujian, MNE ≈ 13 m, Köppen Cfa.
- Lieu « Xian de Zhenghe (Xiongshan) » (origine) : 27.3644 N, 118.8571 E, précision ≈ 20 km, source G01 (GeoNames « Xiongshan », admin2 3507). Contrôle : province NE = Fujian, MNE ≈ 226 m, Köppen Cfa.
  - [C023] origine — Baihao Yinzhen : xian de Fuding et Zhenghe — « Fuding and Zhenghe counties, Fujian Province » (S31, étaye, confiance haute)
  - [C025] conservation — Thé blanc de Zhenghe : changements faibles 3–6 mois, marqués 6–12 mois — « small from 3 months to 6 months and large from 6 months to 12 months » (S46, partiel, confiance moyenne)

### 16. Bai Mudan (jeune) — 白牡丹 (Bái Mǔdān)

- Liste d’origine : « Bai Mudan », classe 2, texte « De 1 à 2 ans », région « Fujian ».
- Normalisation : famille Thés blancs ; procédé : blanc (bourgeon + feuilles) ; nature : produit ; alias : White Peony.
- Durée : statut **contesté** ; classe révisée : non établie ; Thés blancs : pour Zhenghe, changements sensoriels faibles de 3 à 6 mois, plus marqués de 6 à 12 mois ; conditions recommandées 25 °C / 40 % HR (S46). La même famille est aussi vieillie (entrées 43–45) : la classe « 1–2 ans » décrit un choix de consommation, pas une limite. Sources : S46;S41.
- Origine : confiance moyenne ; sources : S18. Fujian ; Fuding Da Bai à l’est, Zhenghe Da Bai au nord (S18).
- Lieu « Fuding » (production (cultivar Fuding Da Bai)) : 27.3273 N, 120.2140 E, précision ≈ 20 km, source G01 (GeoNames « Fuding », admin2 3509). Contrôle : province NE = Fujian, MNE ≈ 13 m, Köppen Cfa.
- Lieu « Xian de Zhenghe (Xiongshan) » (production (cultivar Zhenghe Da Bai)) : 27.3644 N, 118.8571 E, précision ≈ 20 km, source G01 (GeoNames « Xiongshan », admin2 3507). Contrôle : province NE = Fujian, MNE ≈ 226 m, Köppen Cfa.
  - [C024] cultivar — Bai Mudan : Fuding Da Bai à l’est, Zhenghe Da Bai au nord du Fujian — « In eastern Fujian, the cultivar Fuding Da Bai is used. » (S18, étaye, confiance moyenne)

### 17. Tieguanyin d’Anxi, style qingxiang (peu torréfié) — 安溪铁观音 (Tiěguānyīn)

- Liste d’origine : « Tie Guan Yin qingxiang », classe 2, texte « De 1 à 2 ans », région « Fujian ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong peu oxydé, peu torréfié ; nature : produit (IG) – style léger ; alias : Iron Goddess.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance haute ; sources : S01;S12. IG « Anxi Tie Guan Yin » annexe III (S01) ; le Tieguanyin d’Anxi est plus léger que celui de Muzha (S12).
- Lieu « Anxi » (origine (IG)) : 25.0571 N, 118.1820 E, précision ≈ 20 km, source G01 (GeoNames « Anxi », admin2 3505). Contrôle : province NE = Fujian, MNE ≈ 51 m, Köppen Cfa.
  - [C026] origine — IG Anxi Tie Guan Yin – annexe III — « 安溪铁观音 Anxi Tie Guan Yin » (S01, étaye, confiance haute)

### 18. Oolong de haute montagne d’Alishan — 阿里山 (Ālǐshān)

- Liste d’origine : « Alishan », classe 2, texte « De 1 à 2 ans », région « Taïwan ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong peu oxydé ; nature : appellation régionale ; alias : gaoshan cha.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance moyenne ; sources : S12. Région de haute montagne ; nom générique très répandu pour des oolongs légers (S12).
- Lieu « Canton d’Alishan » (origine régionale) : 23.3500 N, 120.8000 E, précision ≈ 15 km, source G02 (https://en.wikipedia.org/wiki/Alishan,_Chiayi). Contrôle : province NE = Taïwan, MNE ≈ 1476 m, Köppen Cwb.

### 19. Oolong de Lishan — 梨山 (Líshān)

- Liste d’origine : « Lishan », classe 2, texte « De 1 à 2 ans », région « Taïwan ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong peu oxydé ; nature : appellation régionale.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance faible ; sources : S12. Cultivé au-dessus de 2 200 m (S12). Localisation administrative de Lishan non vérifiée dans une source lue.
- Lieu « District de Heping (Lishan) » (origine régionale (rattachement à vérifier)) : 24.2667 N, 121.1500 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Heping_District,_Taichung). Contrôle : province NE = Taïwan, MNE ≈ 2182 m, Köppen Cfb.
  - [C027] altitude — Lishan cultivé au-dessus de 2 200 m — « Grown at altitudes above 2,200 meters » (S12, étaye, confiance moyenne)

### 20. Oolong de Dayuling — 大禹嶺 (Dàyǔlǐng)

- Liste d’origine : « Dayuling », classe 2, texte « De 1 à 2 ans », région « Taïwan ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong peu oxydé ; nature : appellation régionale.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance moyenne ; sources : S12. Cultivé au-dessus de 2 500 m ; fraudes signalées (S12). Point = col de Dayuling.
- Lieu « Col de Dayuling » (origine régionale) : 24.1807 N, 121.3100 E, précision ≈ 5 km, source G02 (https://en.wikipedia.org/wiki/Dayuling). Contrôle : province NE = Taïwan, MNE ≈ 2669 m, Köppen ET.
  - [C028] altitude — Dayuling cultivé au-dessus de 2 500 m — « Grown at altitudes above 2,500 meters. » (S12, étaye, confiance moyenne)

### 21. Jin Xuan (cultivar TTES n° 12) — 金萱 (Jīnxuān)

- Liste d’origine : « Jin Xuan », classe 2, texte « De 1 à 2 ans », région « Taïwan ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong ; nature : cultivar (pas une aire géographique) ; alias : TTES #12; Milk Oolong; #27 (selon S12).
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance haute ; sources : S11;S12. Cultivar créé à Taïwan par la station TRES (années 1980) (S11, S12). Ce n’est pas une aire : aucun point n’est dessiné. Contradiction sur l’aptitude à l’altitude (S11 vs S12).
- Corrections : Distinction cultivar / lieu introduite.
- Lieu « Taïwan (île) » (sélection et culture (cultivar, non localisé)) : lien régional, sans point ni contour établi — non cartographié.
  - [C029] nature — Jin Xuan = cultivar sélectionné par la TRES — « A new cultivar developed by TRES through selective breeding. » (S12, étaye, confiance haute)
  - [C030] altitude — Contradiction : cultivé en altitude (S11) / peu adapté à la haute montagne (S12) — « Jin Xuan tea is cultivated at higher altitudes » (S11, contredit, confiance faible)

### 22. Fenghuang Dancong « Mi Lan Xiang » — 蜜兰香 (Mìlán xiāng)

- Liste d’origine : « Dancong Mi Lan Xiang », classe 2, texte « De 1 à 2 ans », région « Guangdong ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong ; nature : type aromatique d’un produit (IG) ; alias : Honey Orchid.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance moyenne ; sources : S34;S01. Mont Fenghuang, village de Wudong (S34, commercial) ; IG « Fenghuang Dan Cong » annexe III (S01).
- Lieu « Chaozhou (mont Fenghuang) » (origine (mont Fenghuang, rattachement à vérifier)) : 23.6540 N, 116.6226 E, précision ≈ 35 km, source G01 (GeoNames « Chaozhou », admin2 4451). Contrôle : province NE = Guangdong, MNE ≈ 18 m, Köppen Cfa.
  - [C031] origine — Dancong : mont Fenghuang, village de Wudong — « On Fenghuang Mountain (Fènghuáng Shān 凤凰山) » (S34, indice, confiance moyenne)
  - [C033] origine — IG Fenghuang Dan Cong – annexe III — « 凤凰单丛 Fenghuang Dan Cong » (S01, étaye, confiance haute)

### 23. Fenghuang Dancong « Ya Shi Xiang » (Yinhua Xiang) — 鸭屎香 (Yāshǐ xiāng)

- Liste d’origine : « Dancong Ya Shi Xiang », classe 2, texte « De 1 à 2 ans », région « Guangdong ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong ; nature : type aromatique d’un produit (IG) ; alias : Duck Shit Aroma; nom standard Yinhua Xiang 银花香.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance moyenne ; sources : S34;S01. Nom standard Yinhua Xiang (S34) ; IG Fenghuang Dan Cong (S01).
- Lieu « Chaozhou (mont Fenghuang) » (origine (mont Fenghuang, rattachement à vérifier)) : 23.6540 N, 116.6226 E, précision ≈ 35 km, source G01 (GeoNames « Chaozhou », admin2 4451). Contrôle : province NE = Guangdong, MNE ≈ 18 m, Köppen Cfa.
  - [C032] nom — Ya Shi Xiang a pour nom standard Yinhua Xiang — « Standard name: Yinhua Xiang (银花香) » (S34, indice, confiance moyenne)

### 24. Dian Hong —  (Diānhóng)

- Liste d’origine : « Dian Hong », classe 3, texte « De 2 à 5 ans », région « Yunnan ».
- Normalisation : famille Thés rouges (hong cha) ; procédé : rouge (hong cha) ; nature : produit ; alias : Yunnan black.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Le thé noir conserve sa saveur plusieurs années » (S17, encyclopédique) ; aucune étude spécifique lue. Sources : S17.
- Origine : confiance faible ; sources : S33. Origine associée au xian de Fengqing (S33, source commerciale lue en résumé). À confirmer.
- Lieu « Xian de Fengqing » (origine (à confirmer)) : 24.5800 N, 99.9280 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Fengqing_County). Contrôle : province NE = Yunnan, MNE ≈ 1624 m, Köppen Cwb.

### 25. Keemun (Qimen hongcha) — 祁门红茶 (Qímén hóngchá)

- Liste d’origine : « Keemun », classe 3, texte « De 2 à 5 ans », région « Anhui ».
- Normalisation : famille Thés rouges (hong cha) ; procédé : rouge, flétrissage et oxydation lents ; nature : produit ; alias : Qimen.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Le thé noir conserve sa saveur plusieurs années » (S17, encyclopédique) ; aucune étude spécifique lue. Sources : S17.
- Origine : confiance haute ; sources : S15. Produit exclusivement dans le xian de Qimen ; première production 1875 (S15).
- Lieu « Xian de Qimen » (origine) : 29.8443 N, 117.7194 E, précision ≈ 25 km, source G01 (GeoNames « Qishan », admin2 3410 ; concordant avec Wikipédia Qimen_County (29.854, 117.717)). Contrôle : province NE = Anhui, MNE ≈ 162 m, Köppen Cfa.
  - [C034] origine — Keemun : exclusivement xian de Qimen ; 1875 — « Original Keemun is produced exclusively in the Qimen County in the south of Anhui province. » (S15, étaye, confiance haute)

### 26. Zhengshan Xiaozhong (Lapsang souchong) — 正山小种 (Zhèngshān Xiǎozhǒng)

- Liste d’origine : « Zhengshan Xiaozhong / Lapsang Souchong », classe 3, texte « De 2 à 5 ans », région « Fujian ».
- Normalisation : famille Thés rouges (hong cha) ; procédé : rouge, version traditionnelle fumée au pin ; nature : produit (IG) ; alias : Lapsang souchong.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Le thé noir conserve sa saveur plusieurs années » (S17, encyclopédique) ; aucune étude spécifique lue. Sources : S17.
- Origine : confiance haute ; sources : S16;S01. Monts Wuyi (S16) ; variante non fumée développée à Tongmuguan (S16) ; IG annexe III (S01).
- Lieu « Monts Wuyi » (origine) : 27.7170 N, 117.6830 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Wuyi_Mountains). Contrôle : province NE = Fujian, MNE ≈ 1262 m, Köppen Cfa.
  - [C035] origine — Lapsang : monts Wuyi ; variante non fumée à Tongmuguan — « The tea originates from the Wuyi Mountains region of Fujian » (S16, étaye, confiance haute)

### 27. Jin Jun Mei —  (Jīn Jùn Méi)

- Liste d’origine : « Jin Jun Mei », classe 3, texte « De 2 à 5 ans », région « Fujian ».
- Normalisation : famille Thés rouges (hong cha) ; procédé : rouge (bourgeons) ; nature : produit.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Le thé noir conserve sa saveur plusieurs années » (S17, encyclopédique) ; aucune étude spécifique lue. Sources : S17.
- Origine : confiance non vérifiée ; sources : aucune. Origine (monts Wuyi selon la liste fournie) non confirmée par une source lue : à vérifier.
- Lieu « Monts Wuyi » (origine selon la liste fournie (non vérifiée)) : 27.7170 N, 117.6830 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Wuyi_Mountains). Contrôle : province NE = Fujian, MNE ≈ 1262 m, Köppen Cfa.

### 28. Ying Hong n° 9 (Yingde) —  (Yīnghóng jiǔ hào)

- Liste d’origine : « Ying Hong 9 », classe 3, texte « De 2 à 5 ans », région « Guangdong ».
- Normalisation : famille Thés rouges (hong cha) ; procédé : rouge ; nature : cultivar / produit ; alias : Yinghong No. 9.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Le thé noir conserve sa saveur plusieurs années » (S17, encyclopédique) ; aucune étude spécifique lue. Sources : S17.
- Origine : confiance moyenne ; sources : S01. IG « Yingde Hong Cha » annexe III (S01) ; le statut de cultivar de « Ying Hong 9 » n’a pas été vérifié dans une source lue.
- Lieu « Yingde » (origine (IG Yingde Hong Cha)) : 24.1659 N, 113.4127 E, précision ≈ 15 km, source G01 (GeoNames « Yingcheng », admin2 4418 ; concordant avec Wikipédia Yingde (24.21, 113.401)). Contrôle : province NE = Guangdong, MNE ≈ 29 m, Köppen Cfa.
  - [C036] origine — IG Yingde Hong Cha – annexe III — « 英德红茶 Yingde Hong Cha » (S01, étaye, confiance haute)

### 29. Yi Hong (Yichang / Yidu) — 宜都宜红茶 (Yíhóng)

- Liste d’origine : « Yichang Hong », classe 3, texte « De 2 à 5 ans », région « Hubei ».
- Normalisation : famille Thés rouges (hong cha) ; procédé : rouge ; nature : produit (IG) ; alias : Yihong gongfu.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Le thé noir conserve sa saveur plusieurs années » (S17, encyclopédique) ; aucune étude spécifique lue. Sources : S17.
- Origine : confiance moyenne ; sources : S01. IG « Yidu Yi Hong Cha » annexe III (S01) ; Yidu relève de Yichang.
- Lieu « Yichang (Yidu) » (origine (IG Yidu)) : 30.7144 N, 111.2847 E, précision ≈ 40 km, source G01 (GeoNames « Yichang », admin2 4205). Contrôle : province NE = Hubei, MNE ≈ 68 m, Köppen Cwa.
  - [C037] origine — IG Yidu Yi Hong Cha – annexe III — « 宜都宜红茶 Yidu Yi Hong Cha » (S01, étaye, confiance haute)

### 30. Hunan Hong (Huhong) —  (Húhóng)

- Liste d’origine : « Hunan Hong », classe 3, texte « De 2 à 5 ans », région « Hunan ».
- Normalisation : famille Thés rouges (hong cha) ; procédé : rouge ; nature : appellation régionale.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Le thé noir conserve sa saveur plusieurs années » (S17, encyclopédique) ; aucune étude spécifique lue. Sources : S17.
- Origine : confiance non vérifiée ; sources : aucune. Aucune source lue ne localise ce thé à une échelle infra-provinciale : lien régional (Hunan) sans point.
- Lieu « Hunan » (région (non localisée)) : lien régional, sans point ni contour établi — non cartographié.

### 31. Dongfang Meiren / Oriental Beauty (Bai Hao) — 東方美人 (Dōngfāng měirén)

- Liste d’origine : « Bai Hao (Oriental Beauty) », classe 3, texte « De 2 à 5 ans », région « Taïwan ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong très oxydé (~70 %), non torréfié, feuilles piquées par Jacobiasca formosana ; nature : produit ; alias : Bai Hao 白毫.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance haute ; sources : S13. Originaire du comté de Hsinchu ; Beipu et Emei centres de production ; 300–800 m (S13).
- Lieu « Emei (comté de Hsinchu) » (centre de production) : 24.6789 N, 121.0000 E, précision ≈ 8 km, source G02 (https://en.wikipedia.org/wiki/Emei,_Hsinchu). Contrôle : province NE = Taïwan, MNE ≈ 130 m, Köppen Cfa.
  - [C038] origine — Oriental Beauty : comté de Hsinchu ; Beipu et Emei — « Beipu and Emei in Hsinchu County are noted centers of production » (S13, étaye, confiance haute)

### 32. Tieguanyin traditionnel torréfié — 铁观音 (Tiěguānyīn)

- Liste d’origine : « Tie Guan Yin traditionnel torréfié », classe 3, texte « De 2 à 5 ans », région « Fujian ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong torréfié ; nature : style de transformation.
- Durée : statut **non documenté** ; classe révisée : non établie ; La torréfaction réduit amertume et astringence (S42) ; aucune donnée de durée de conservation lue. Sources : S42.
- Origine : confiance haute ; sources : S01;S12. Style d’Anxi (S01) ; un Tieguanyin taïwanais (Muzha) est aussi plus torréfié (S12).
- Lieu « Anxi » (style d’Anxi) : 25.0571 N, 118.1820 E, précision ≈ 20 km, source G01 (GeoNames « Anxi », admin2 3505). Contrôle : province NE = Fujian, MNE ≈ 51 m, Köppen Cfa.
  - [C039] procédé — La torréfaction réduit amertume et astringence (pas de donnée de stockage) — « Roasting decreases bitterness, astringency but increases sweet aftertaste. » (S42, partiel, confiance moyenne)

### 33. Da Hong Pao (yancha) — 武夷山大红袍 (Dà Hóng Páo)

- Liste d’origine : « Da Hong Pao », classe 4, texte « De 5 à 15 ans », région « Fujian ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong de roche torréfié ; nature : produit (IG) ; alias : Big Red Robe.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance haute ; sources : S01. IG « Wuyishan Da Hong Pao » et « Wuyi Yan Cha » annexe III (S01).
- Lieu « Monts Wuyi » (origine (IG)) : 27.7170 N, 117.6830 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Wuyi_Mountains). Contrôle : province NE = Fujian, MNE ≈ 1262 m, Köppen Cfa.
  - [C040] origine — IG Wuyishan Da Hong Pao – annexe III — « 武夷山大红袍 Wuyishan Da Hong Pao » (S01, étaye, confiance haute)

### 34. Rou Gui (yancha) — 肉桂 (Ròuguì)

- Liste d’origine : « Rou Gui », classe 4, texte « De 5 à 15 ans », région « Fujian ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong de roche torréfié ; nature : cultivar de Wuyi yancha ; alias : Cinnamon.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance moyenne ; sources : S34;S01. Cultivar de thé de roche de Wuyi (S34) ; IG Wuyi Yan Cha (S01).
- Lieu « Monts Wuyi » (origine (IG Wuyi Yan Cha)) : 27.7170 N, 117.6830 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Wuyi_Mountains). Contrôle : province NE = Fujian, MNE ≈ 1262 m, Köppen Cfa.
  - [C041] cultivar — Rou Gui = cultivar de thé de roche de Wuyi — « Wuyi rock tea cultivar Rougui (肉桂) » (S34, indice, confiance moyenne)

### 35. Shui Xian (yancha) —  (Shuǐxiān)

- Liste d’origine : « Shui Xian », classe 4, texte « De 5 à 15 ans », région « Fujian ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong de roche torréfié ; nature : cultivar ; alias : Narcissus.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance faible ; sources : S05;S01. Famille oolong (S05) ; rattachement à Wuyi par l’IG générique Wuyi Yan Cha (S01) ; Shui Xian existe aussi ailleurs.
- Lieu « Monts Wuyi » (origine (IG Wuyi Yan Cha, rattachement générique)) : 27.7170 N, 117.6830 E, précision ≈ 25 km, source G02 (https://en.wikipedia.org/wiki/Wuyi_Mountains). Contrôle : province NE = Fujian, MNE ≈ 1262 m, Köppen Cfa.

### 36. Dong Ding (Lugu) — 凍頂 (Dòngdǐng)

- Liste d’origine : « Dong Ding », classe 4, texte « De 5 à 15 ans », région « Taïwan ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong torréfié (charbon) ; nature : produit / appellation ; alias : Tung Ting.
- Durée : statut **non documenté** ; classe révisée : non établie ; Une forme vieillie est appréciée (S12) ; aucune durée étayée. Sources : S12.
- Origine : confiance haute ; sources : S12;S14. Village de Dongding, Lugu, Nantou ; cultivar Qingxin introduit des monts Wuyi (S12, S14). Du « Dong Ding » peut provenir d’ailleurs (S14).
- Lieu « Lugu (comté de Nantou) » (origine (village de Dongding)) : 23.7500 N, 120.7331 E, précision ≈ 8 km, source G02 (https://en.wikipedia.org/wiki/Lugu,_Nantou). Contrôle : province NE = Taïwan, MNE ≈ 377 m, Köppen Cwa.
  - [C042] origine — Dong Ding : village de Dongding, Lugu, Nantou (1855) — « planted them in Dongding Village ( Lugu, Nantou County). » (S12, étaye, confiance haute)

### 37. Pu’er shu (mûr) — 熟普洱 (Shú pǔ’ěr)

- Liste d’origine : « Shou puerh », classe 4, texte « De 5 à 15 ans », région « Yunnan ».
- Normalisation : famille Pu’er shu (mûr) ; procédé : fermentation en tas (wodui) ; nature : catégorie de procédé ; alias : ripe / cooked pu-erh.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Certains collectionneurs estiment que le shu ne doit pas vieillir plus d’une décennie » (S32) ; S20 : « jusqu’à 10 ou 15 ans » sans référence. Sources : S32;S20.
- Origine : confiance haute ; sources : S32;S01. Wodui mis au point en 1973 par la fabrique de thé de Kunming ; production de masse dès 1975 (S32) ; IG « Pu’er Cha » annexe III (S01). L’attribution à Menghai est signalée « failed verification » (S32).
- Lieu « Kunming » (mise au point du procédé (1973)) : 25.0389 N, 102.7183 E, précision ≈ 10 km, source G01 (GeoNames « Kunming », admin2 5301). Contrôle : province NE = Yunnan, MNE ≈ 1897 m, Köppen Cwb.
- Lieu « Yunnan » (production (Yunnan)) : lien régional, sans point ni contour établi — non cartographié.
  - [C043] histoire — Wodui mis au point en 1973 par la fabrique de Kunming — « The wòduī (渥堆) fermentation process developed in 1973 by the Kunming Tea Factory. » (S32, étaye, confiance moyenne)
  - [C044] conservation — Certains collectionneurs : shu à ne pas vieillir plus d’une décennie — « Some tea collectors believe "ripened" Shu Cha should not be aged for more than a decade. » (S32, partiel, confiance faible)

### 38. Fu Zhuan d’Anhua — 茯砖茶 (Fú zhuān)

- Liste d’origine : « Fu Zhuan », classe 4, texte « De 5 à 15 ans », région « Hunan ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha compressé (fleurs dorées) ; nature : produit ; alias : Fu brick.
- Durée : statut **non documenté** ; classe révisée : non établie ; « Le thé post-fermenté prend généralement de la valeur avec l’âge » (S20, général) ; aucune étude de durée lue. Sources : S20.
- Origine : confiance haute ; sources : S21;S20;S01. Anhua, l’une des origines du hei cha ; savoir-faire Fuzhuan et Qianliang inscrit à l’UNESCO en 2022 (S21) ; IG Anhua Hei Cha annexe III (S01). Un Fu zhuan existe aussi à Jingyang, Shaanxi (S20 ; IG annexe V, S01).
- Lieu « Xian d’Anhua (Dongping) » (origine) : 28.3771 N, 111.2075 E, précision ≈ 30 km, source G01 (GeoNames « Dongping », admin2 4309). Contrôle : province NE = Hunan, MNE ≈ 109 m, Köppen Cfa.
  - [C045] origine — Anhua, l’une des origines du hei cha — « Anhua County in Yiyang City is one of the origins of Chinese dark tea » (S21, étaye, confiance haute)

### 39. Tian Jian d’Anhua —  (Tiān jiān)

- Liste d’origine : « Tian Jian », classe 4, texte « De 5 à 15 ans », région « Hunan ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha en vrac (paniers) ; nature : produit.
- Durée : statut **non documenté** ; classe révisée : non établie ; « Le thé post-fermenté prend généralement de la valeur avec l’âge » (S20, général) ; aucune étude de durée lue. Sources : S20.
- Origine : confiance haute ; sources : S21;S01. Série des « trois jian » d’Anhua (S21).
- Lieu « Xian d’Anhua (Dongping) » (origine) : 28.3771 N, 111.2075 E, précision ≈ 30 km, source G01 (GeoNames « Dongping », admin2 4309). Contrôle : province NE = Hunan, MNE ≈ 109 m, Köppen Cfa.

### 40. Qian Liang d’Anhua (jeune) —  (Qiān liǎng)

- Liste d’origine : « Qian Liang (jeune) », classe 4, texte « De 5 à 15 ans », région « Hunan ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha compressé en rouleau ; nature : produit ; alias : Mille taels (rouleau).
- Durée : statut **non documenté** ; classe révisée : non établie ; « Le thé post-fermenté prend généralement de la valeur avec l’âge » (S20, général) ; aucune étude de durée lue. Sources : S20.
- Origine : confiance haute ; sources : S21;S01. Série Qianliang d’Anhua ; UNESCO 2022 (S21).
- Lieu « Xian d’Anhua (Dongping) » (origine) : 28.3771 N, 111.2075 E, précision ≈ 30 km, source G01 (GeoNames « Dongping », admin2 4309). Contrôle : province NE = Hunan, MNE ≈ 109 m, Köppen Cfa.
  - [C046] patrimoine — Savoir-faire Qianliang et Fuzhuan inscrit à l’UNESCO (2022) — « the craftsmanship of Qianliang tea and Fuzhuan tea was inscribed on the UNESCO Representative List » (S21, étaye, confiance haute)

### 41. Qing Zhuan (brique verte du Hubei) — 湖北青砖茶 (Qīng zhuān)

- Liste d’origine : « Qing Zhuan », classe 4, texte « De 5 à 15 ans », région « Hubei ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha compressé ; nature : produit (IG) ; alias : Lao qing cha; Chuan zi zhuan.
- Durée : statut **non documenté** ; classe révisée : non établie ; S35 (commercial) affirme un potentiel « pratiquement illimité » : non retenu comme preuve. Sources : S35.
- Origine : confiance moyenne ; sources : S20;S35;S01. Hubei (S20) ; Xianning, Chibi, Yangloudong (S35, commercial) ; IG « Chibi Qing Zhuan Cha » annexe V (S01).
- Lieu « Chibi (Puqi) » (production (Chibi)) : 29.7167 N, 113.8833 E, précision ≈ 20 km, source G01 (GeoNames « Puqi », admin2 4212 (Xianning)). Contrôle : province NE = Hubei, MNE ≈ 36 m, Köppen Cfa.
  - [C047] origine — Qing Zhuan : ville de Xianning, Chibi (source commerciale) — « Qīng Zhuān is produced in Xiánníng City (咸宁市, Xiánníng Shì), Hubei Province » (S35, indice, confiance faible)
  - [C048] conservation — Potentiel « pratiquement illimité » (affirmation commerciale non démontrée) — « Practically unlimited. » (S35, non retenu, confiance faible)

### 42. Kang Zhuan et thé tibétain (zang cha) de Ya’an — 康砖; 藏茶 (Kāng zhuān; Zàng chá)

- Liste d’origine : « Kang Zhuan et thés tibétains », classe 4, texte « De 5 à 15 ans », région « Sichuan ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha compressé (wodui ~45 jours selon S36) ; nature : produit / groupe de produits ; alias : Sichuan bian cha; Nanlu bian cha.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Âge optimal 5–15 ans » selon S36 (commercial) : indice non démontré. Sources : S36.
- Origine : confiance moyenne ; sources : S36;S20. Ya’an, historiquement aussi Yingjing, Yibin, Leshan (S36, commercial) ; zang cha (S20).
- Lieu « Ya’an (district de Mingshan, mont Mengding) » (production) : 29.9852 N, 102.9990 E, précision ≈ 30 km, source G01 (GeoNames « Ya’an », admin2 5118). Contrôle : province NE = Sichuan, MNE ≈ 604 m, Köppen Cwa.
- Lieu « Xian de Yingjing » (production historique) : 29.7922 N, 102.8447 E, précision ≈ 20 km, source G02 (https://en.wikipedia.org/wiki/Yingjing_County). Contrôle : province NE = Sichuan, MNE ≈ 759 m, Köppen Cwa.
  - [C049] conservation — « Âge optimal 5–15 ans » (affirmation commerciale) — « Optimal age for drinking — 5–15 years. » (S36, indice, confiance faible)

### 43. Shoumei vieilli — 寿眉 (Shòuméi)

- Liste d’origine : « Blancs vieillis en galette : Shoumei », classe 5, texte « De 15 à 30 ans, avec un pic de bonification », région « Fujian (Fuding, Zhenghe) ».
- Normalisation : famille Thés blancs ; procédé : blanc (feuilles), souvent pressé ; nature : profil vieilli.
- Durée : statut **contesté** ; classe révisée : non établie ; Bai Mudan stocké 15–16 ans : baisse des catéchines (EGCG −74 à −86 %), profil plus doux (S41) ; aucun « pic » démontré ; conditions de stockage non décrites. Sources : S41;S45.
- Origine : confiance moyenne ; sources : S19. Fujian et Guangxi (S19) ; sous-produit de la production de Baihao Yinzhen, cultivars Da Bai (S19).
- Lieu « Fuding » (production (liste fournie)) : 27.3273 N, 120.2140 E, précision ≈ 20 km, source G01 (GeoNames « Fuding », admin2 3509). Contrôle : province NE = Fujian, MNE ≈ 13 m, Köppen Cfa.
- Lieu « Xian de Zhenghe (Xiongshan) » (production (liste fournie)) : 27.3644 N, 118.8571 E, précision ≈ 20 km, source G01 (GeoNames « Xiongshan », admin2 3507). Contrôle : province NE = Fujian, MNE ≈ 226 m, Köppen Cfa.
  - [C050] conservation — Bai Mudan 15/16 ans : baisse des flavanols, goût plus doux — « the concentrations of flavanols, dimeric catechins, and amino acids decreased over time » (S41, partiel, confiance moyenne)

### 44. Bai Mudan vieilli — 白牡丹 (Bái Mǔdān)

- Liste d’origine : « Blancs vieillis en galette : Bai Mudan », classe 5, texte « De 15 à 30 ans, avec un pic de bonification », région « Fujian (Fuding, Zhenghe) ».
- Normalisation : famille Thés blancs ; procédé : blanc ; nature : profil vieilli (même produit que T16).
- Durée : statut **contesté** ; classe révisée : non établie ; Bai Mudan stocké 15–16 ans : baisse des catéchines (EGCG −74 à −86 %), profil plus doux (S41) ; aucun « pic » démontré ; conditions de stockage non décrites. Sources : S41;S45.
- Origine : confiance moyenne ; sources : S18;S41. Même produit que l’entrée 16 à un autre âge (doublon intentionnel conservé).
- Lieu « Fuding » (production) : 27.3273 N, 120.2140 E, précision ≈ 20 km, source G01 (GeoNames « Fuding », admin2 3509). Contrôle : province NE = Fujian, MNE ≈ 13 m, Köppen Cfa.
- Lieu « Xian de Zhenghe (Xiongshan) » (production) : 27.3644 N, 118.8571 E, précision ≈ 20 km, source G01 (GeoNames « Xiongshan », admin2 3507). Contrôle : province NE = Fujian, MNE ≈ 226 m, Köppen Cfa.
  - [C051] conservation — Aucun pic de bonification démontré (échantillons 0–3 et 15/16 ans) — « transitioned into a sweeter and mellower taste profile » (S41, partiel, confiance moyenne)

### 45. Gong Mei vieilli —  (Gòngméi)

- Liste d’origine : « Blancs vieillis en galette : Gong Mei », classe 5, texte « De 15 à 30 ans, avec un pic de bonification », région « Fujian (Fuding, Zhenghe) ».
- Normalisation : famille Thés blancs ; procédé : blanc ; nature : profil vieilli.
- Durée : statut **contesté** ; classe révisée : non établie ; Bai Mudan stocké 15–16 ans : baisse des catéchines (EGCG −74 à −86 %), profil plus doux (S41) ; aucun « pic » démontré ; conditions de stockage non décrites. Sources : S41;S45.
- Origine : confiance non vérifiée ; sources : aucune. Aucune source lue sur l’origine du Gong Mei : localisation Fuding/Zhenghe reprise de la liste fournie, non confirmée.
- Lieu « Fuding » (production selon la liste fournie (non vérifiée)) : 27.3273 N, 120.2140 E, précision ≈ 20 km, source G01 (GeoNames « Fuding », admin2 3509). Contrôle : province NE = Fujian, MNE ≈ 13 m, Köppen Cfa.
- Lieu « Xian de Zhenghe (Xiongshan) » (production selon la liste fournie (non vérifiée)) : 27.3644 N, 118.8571 E, précision ≈ 20 km, source G01 (GeoNames « Xiongshan », admin2 3507). Contrôle : province NE = Fujian, MNE ≈ 226 m, Köppen Cfa.

### 46. Liu Bao — 六堡茶 (Liùbǎo chá)

- Liste d’origine : « Liu Bao », classe 5, texte « De 15 à 30 ans, avec un pic de bonification », région « Guangxi (Wuzhou) ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha ; nature : produit (IG) ; alias : Liu Pao.
- Durée : statut **non documenté** ; classe révisée : non établie ; « Le thé post-fermenté prend généralement de la valeur avec l’âge » (S20, général) ; aucune étude de durée lue. Sources : S20.
- Origine : confiance moyenne ; sources : S20;S01. Guangxi (S20) ; IG « Liu Pao Tea » annexe V (S01). Le bourg de Liubao (xian de Cangwu, Wuzhou) n’a pas été géoréférencé.
- Lieu « Xian de Cangwu » (origine (bourg de Liubao, non géoréférencé)) : 23.8450 N, 111.5440 E, précision ≈ 60 km, source G02 (https://en.wikipedia.org/wiki/Cangwu_County). Contrôle : province NE = Guangxi, MNE ≈ 49 m, Köppen Cfa.
- Lieu « Wuzhou » (préfecture / commerce (liste fournie)) : 23.4805 N, 111.2885 E, précision ≈ 15 km, source G01 (GeoNames « Wuzhou », admin2 4504). Contrôle : province NE = Guangxi, MNE ≈ 72 m, Köppen Cfa.

### 47. Liu An (Qimen An Cha), thé en panier — 六安茶; 祁门安茶 (Liù’ān chá; Qímén ān chá)

- Liste d’origine : « Liu An », classe 5, texte « De 15 à 30 ans, avec un pic de bonification », région « Anhui ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha en panier de bambou ; nature : produit ; alias : Lu’an basket tea 六安篮茶.
- Durée : statut **indicatif** ; classe révisée : non établie ; « Idéalement vieilli au moins trois ans » (S23) ; S22 évoque une capacité de vieillissement. Classe 15–30 ans non étayée. Sources : S23;S22.
- Origine : confiance moyenne ; sources : S22;S23;S20. Aujourd’hui reconnu comme Qimen An Cha, produit autour de Luxi, sud du xian de Qimen (S22, commercial). Le nom renvoie à Lu’an (S23). Ne pas confondre avec le Lu’an Guapian (vert).
- Corrections : Origine précisée : Qimen (production) ≠ Lu’an (nom).
- Lieu « Xian de Qimen » (production actuelle (Luxi)) : 29.8443 N, 117.7194 E, précision ≈ 25 km, source G01 (GeoNames « Qishan », admin2 3410 ; concordant avec Wikipédia Qimen_County (29.854, 117.717)). Contrôle : province NE = Anhui, MNE ≈ 162 m, Köppen Cfa.
- Lieu « Lu’an » (origine du nom) : 31.7356 N, 116.5169 E, précision ≈ 10 km, source G01 (GeoNames « Lu’an », admin2 3415). Contrôle : province NE = Anhui, MNE ≈ 74 m, Köppen Cfa.
  - [C052] origine — Liu An aujourd’hui Qimen An Cha, autour de Luxi (sud du xian de Qimen) — « a tea produced in the traditional tea villages around Luxi (芦溪) in southern Qimen County, Anhui. » (S22, indice, confiance moyenne)
  - [C053] conservation — Idéalement vieilli au moins trois ans — « It should ideally be aged for at least three years » (S23, indice, confiance faible)

### 48. Oolongs vieillis et retorréfiés —  (lǎo wūlóng)

- Liste d’origine : « Oolongs vieillis, retorréfiés », classe 5, texte « De 15 à 30 ans, avec un pic de bonification », région « Taïwan, Fujian ».
- Normalisation : famille Oolongs (wulong) ; procédé : oolong retorréfié périodiquement ; nature : catégorie de pratique ; alias : aged oolong.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de conservation spécifique consultée. Sources : aucune.
- Origine : confiance faible ; sources : S12. Catégorie de pratique, non une origine : liens régionaux (Taïwan, Fujian) sans point.
- Lieu « Taïwan (île) » (région (non localisée)) : lien régional, sans point ni contour établi — non cartographié.
- Lieu « Fujian » (région (non localisée)) : lien régional, sans point ni contour établi — non cartographié.

### 49. Pu’er sheng (cru) de vieux arbres — 生普洱 (Shēng pǔ’ěr)

- Liste d’origine : « Sheng puerh de vieux arbres », classe 6, texte « Plus de 30 ans, potentiel quasi illimité », région « Yunnan (Xishuangbanna, Lincang, Puer) ».
- Normalisation : famille Pu’er sheng (cru) ; procédé : sheng compressé ; nature : catégorie ; alias : raw pu-erh; gushu.
- Durée : statut **non documenté** ; classe révisée : non établie ; Sheng de Wenshan suivi 1–10 ans : tournants à 3 et 8 ans, aucune donnée au-delà (S43) ; « jusqu’à plusieurs décennies » relève de la croyance (S32), « jusqu’à 50 ans » sans référence (S20). « Quasi illimité » : non démontré. Sources : S43;S32;S20.
- Origine : confiance haute ; sources : S32;S01. Xishuangbanna (six grandes montagnes à thé, xian de Mengla), Lincang, Simao (Pu’er) cités comme producteurs (S32). « Vieux arbres » non vérifié.
- Lieu « Xishuangbanna » (production (six grandes montagnes, Mengla)) : 22.0000 N, 100.8000 E, précision ≈ 60 km, source G02 (https://en.wikipedia.org/wiki/Xishuangbanna_Dai_Autonomous_Prefecture). Contrôle : province NE = Yunnan, MNE ≈ 555 m, Köppen Aw.
- Lieu « Lincang » (production) : 23.8797 N, 100.0945 E, précision ≈ 40 km, source G01 (GeoNames « Lincang », admin2 5309). Contrôle : province NE = Yunnan, MNE ≈ 1472 m, Köppen Cwb.
- Lieu « Pu’er (Simao) » (production (Simao)) : 22.7886 N, 100.9748 E, précision ≈ 40 km, source G01 (GeoNames « Pu’er », admin2 5308). Contrôle : province NE = Yunnan, MNE ≈ 1323 m, Köppen Cwa.
  - [C054] conservation — Sheng suivi 1–10 ans : tournants à 3 et 8 ans — « key turning points in the third and eighth years of storage » (S43, partiel, confiance moyenne)
  - [C055] conservation — Vieillissement « jusqu’à plusieurs décennies » présenté comme une croyance — « is believed to benefit from careful aging for up to several decades. » (S32, non retenu, confiance faible)
  - [C056] origine — Six grandes montagnes à thé au nord du xian de Mengla (Xishuangbanna) — « a group of mountains in the north of Mengla County, Xishuangbanna, Yunnan » (S32, étaye, confiance moyenne)

### 50. Qian Liang d’Anhua (ancien) —  (Qiān liǎng)

- Liste d’origine : « Hei cha anciens : Qian Liang », classe 6, texte « Plus de 30 ans, potentiel quasi illimité », région « Hunan (Anhua) ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha en rouleau ; nature : profil vieilli (même produit que T40) ; alias : Mille taels.
- Durée : statut **non documenté** ; classe révisée : non établie ; Aucune étude de durée lue. Sources : aucune.
- Origine : confiance haute ; sources : S21. Doublon intentionnel de l’entrée 40 (profil ancien).
- Lieu « Xian d’Anhua (Dongping) » (origine) : 28.3771 N, 111.2075 E, précision ≈ 30 km, source G01 (GeoNames « Dongping », admin2 4309). Contrôle : province NE = Hunan, MNE ≈ 109 m, Köppen Cfa.

### 51. Liu Bao d’avant 1990 (lots anciens) — 六堡茶 (Liùbǎo chá)

- Liste d’origine : « Liu Bao d'avant les années 1990 », classe 6, texte « Plus de 30 ans, potentiel quasi illimité », région « Guangxi ».
- Normalisation : famille Hei cha (hors pu’er) ; procédé : hei cha ; nature : lot / millésime (pas une catégorie).
- Durée : statut **non documenté** ; classe révisée : non établie ; Désigne des lots anciens existants, pas une durée de garde démontrée. Sources : aucune.
- Origine : confiance moyenne ; sources : S20;S01. Un lot ancien et une catégorie ne sont pas interchangeables.
- Lieu « Xian de Cangwu » (origine (bourg de Liubao, non géoréférencé)) : 23.8450 N, 111.5440 E, précision ≈ 60 km, source G02 (https://en.wikipedia.org/wiki/Cangwu_County). Contrôle : province NE = Guangxi, MNE ≈ 49 m, Köppen Cfa.
- Lieu « Wuzhou » (préfecture / commerce (liste fournie)) : 23.4805 N, 111.2885 E, précision ≈ 15 km, source G01 (GeoNames « Wuzhou », admin2 4504). Contrôle : province NE = Guangxi, MNE ≈ 72 m, Köppen Cfa.

## Points restant à vérifier

- Coordonnées propres des villages et bourgs (Longjing, Dongshan, Mengding, Liubao, Tongmu, Lishan, Fenghuang) : non obtenues d’une source consultable ; points représentatifs au niveau de la ville ou du xian, précision affichée.
- Localisation fine de Taiping Houkui, Jin Jun Mei (Tongmu), Dian Hong de Fengqing et Liu Bao (bourg de Liubao, xian de Cangwu) à confirmer sur sources primaires (registres CNIPA des IG, annuaires locaux).
- Durées longues (classes 5–6) : aucune étude publiée consultée ne couvre plus de 16 ans ; ces classes restent « non documentées » ou « contestées ».
- Référence au Journal officiel de l’accord UE–Chine (L 407 du 3.12.2020 selon FAOLEX ; CELEX 22020A1204(01)) : à confirmer sur EUR-Lex, non joignable depuis l’environnement de production.
