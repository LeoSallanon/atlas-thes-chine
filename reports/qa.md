# Recette qualité — atlas-thes-chine

Édition du 2026-11-30. Statuts : **PASS** (vérifié, preuve citée), **FAIL** (écart constaté), **NON TESTÉ** (non exécuté ; raison donnée). Aucun élément n’est marqué PASS sans avoir été exécuté ou inspecté.

## Synthèse

- Livraison **complète** pour la planche (PDF, SVG, PNG), le site, la base, les rapports et le workflow.
- Aucun FAIL bloquant ouvert. Écarts assumés et limites : voir « Écarts et limites » et « Actions restantes ».
- Publication autorisée par Léo le 2026-11-30 : dépôt public LeoSallanon/atlas-thes-chine, site https://leosallanon.github.io/atlas-thes-chine/.

## 1. Corpus des thés

| Contrôle | Statut | Preuve |
|---|---|---|
| Couverture exhaustive des 51 entrées de `THE_INPUT.md` (n° 1–51, aucune omise ni fusionnée) | PASS | `reports/db_checks.json` : teas = 51 ; tableau du site = 51 lignes (test Playwright) ; index de la planche = 51 |
| Intégrité des identifiants et relations (thé ↔ lieu ↔ source ↔ affirmation) | PASS | `scripts/10_build_db.py` : 0 erreur, 0 avertissement (66 liens thé-lieu, 46 sources, 58 affirmations) |
| Champs d’origine conservés à côté des corrections | PASS | `original_label / original_class / original_text / original_region` présents pour 51/51 ; affichés dans les fiches web et l’audit |
| Aucune affirmation sans source ou statut d’incertitude | PASS | chaque entrée a `age_evidence_status` (étayé/indicatif/non documenté/contesté) et `origin_confidence` ; 27 durées « non documentées » assumées |
| Citations ≤ 25 mots | PASS | contrôle automatique dans `10_build_db.py` |
| Alias et doublons intentionnels (ex. Bai Mudan jeune / vieilli, Qian Liang jeune / ancien) | PASS | recherche web « liu bao » → 2 entrées (46, 51) ; « 普洱 » → 2 entrées ; entrées distinctes conservées |
| « Quasi illimité » seulement comme citation d’origine ; avertissement sanitaire | PASS | planche (bandeau rouge + note « Liste d’origine »), site (bandeau, fiches), audit |
| Sources commerciales non suffisantes seules | PASS | 5 sources étiquetées « indice (commercial) » ; aucune origine « haute » fondée uniquement sur elles (audit) |

## 2. SIG

| Contrôle | Statut | Preuve |
|---|---|---|
| CRS : stockage EPSG:4326, planche Albers (25°/47°/105°), web Web Mercator | PASS | `reports/gis_report.md` |
| Géométries valides | PASS | `vectors_report.json` : 1 géométrie de lacs invalide corrigée par `make_valid`, les autres valides |
| Coordonnées finies et dans l’emprise ; point dans la province attendue | PASS | 39/39 lieux ponctuels dans la province attendue (Natural Earth admin-1), `gis_report.md` |
| Points identiques PDF ↔ web | PASS | `web/dist/data/atlas.json` identique octet à octet à `data/processed/atlas.json` ; 0 écart de coordonnées sur 61 entités thé-lieu |
| Pas d’altitude ni de climat fictif | PASS | altitude lue dans le MNE Copernicus (cellule 1 km), Köppen lu dans la grille Rubel ; l’altitude des jardins n’est jamais affirmée |
| Pas de contour de terroir inventé | PASS | aucun polygone de production ; points représentatifs avec précision (cercle si ≥ 30 km) |
| Limites contestées traitées explicitement | PASS | hachures (Aksai Chin, Arunachal Pradesh, etc.), Taïwan non hachuré et expliqué, DMZ coréenne retirée (limite de superposition, pas une frontière) |
| Îles significatives conservées (Hainan, Taïwan, Zhoushan, Penghu…) | PASS | inspection visuelle 300 dpi ; couche `minor_islands` ajoutée au masque terrestre |
| Mer de Chine méridionale | Écart assumé | hors cadre, signalé sur la carte (« îles… souverainetés contestées ») |
| Licence et attribution de chaque couche publiée | PASS (avec réserve) | `sources_licences.md` ; réserve sur la redistribution de la grille Köppen (à confirmer) |

## 3. Planche PDF / SVG / PNG

| Contrôle | Statut | Preuve |
|---|---|---|
| MediaBox A3 paysage | PASS | `pdfinfo` : 1190,55 × 841,89 pt = 420,0 × 297,0 mm, 1 page |
| Polices incorporées (sous-ensembles), texte sélectionnable | PASS | `pdffonts` : Source Sans 3 / Source Serif 4, emb = yes, uni = yes ; `pdftotext` extrait les 51 noms |
| Vecteurs conservés, relief raster 300 dpi | PASS | `pdfimages -list` : rasters à 300 ppi (relief carte et encart, mini-carte Köppen) ; traits et textes vectoriels |
| Plancher typographique 7 pt | PASS | plancher appliqué à tout texte (`MIN_PT`) ; `pdftotext -bbox` : hauteur de boîte minimale 9,28 pt, cohérente avec un corps de 7 pt |
| Marges 8–12 mm | PASS | bloc le plus bas à 287,0 mm (marge 10 mm) ; cadre gauche à 10 mm, colonne droite jusqu’à 410 mm |
| Chevauchements (inspection pleine page puis zones denses à 300 dpi : encart Chine orientale, Sud-Est, Yunnan, delta de la rivière des Perles, légendes, index) | PASS | placement glouton contraint (étiquettes des lieux avant les badges, provinces après les villes) ; corrections après inspection : Monts Wuyi / Zhenghe, Shenzhen / Macao, libellés hypsométriques, matrice, graticule de l’encart |
| Légende famille × durée décodable, 6 classes + statut | PASS | matrice 8 × 6 avec effectifs, lecture du badge, bordure de statut |
| Niveaux de gris | PASS | rendu `pdftoppm -gray` inspecté : le chiffre de classe et le numéro restent lisibles ; la famille se lit aussi par l’index |
| Échelle et repères | PASS | échelle graphique (exacte sur les parallèles standard) sur la carte et l’encart ; graticule ; mention de la projection |
| SVG éditable | PASS | `svg.fonttype = none` : textes conservés en éléments texte |
| PNG haute définition | PASS | 4960 × 3507 px (300 dpi) |
| Impression physique réelle | NON TESTÉ | pas d’imprimante ; à vérifier sur une épreuve A3 (couleurs claires des classes 1–2) |

## 4. Site web

Exécuté : `npm run build && npm test` (Playwright 1.63, Chromium, serveur statique sous `/atlas-thes-chine/`) — **40/40 PASS** (`reports/web_tests.json`, captures dans `reports/screenshots/`).

| Contrôle | Statut | Preuve |
|---|---|---|
| Build de production servi sous le chemin de base | PASS | aucune ressource en échec (bureau et mobile) |
| Erreurs console / réseau | PASS | 0 erreur JS, 0 réponse ≥ 400 |
| Carte et données chargées, regroupement des marqueurs | PASS | canvas présent, groupes puis badges selon le zoom |
| Recherche (accents, pinyin, hanzi), Entrée → fiche | PASS | « liu bao », « 普洱 », « Anxi » |
| Filtres famille, classe d’origine / révisée, statut | PASS | filtre « thés verts » = 11 ; mode révisé : badges non établis grisés |
| Couches (relief, Köppen, limite C, fleuves, provinces, zones contestées, noms) | PASS | couche Köppen activée et vérifiée |
| Téléchargement du PDF | PASS | 200, `application/pdf`, 7,7 Mo |
| Clavier (lien d’évitement, recherche, badges = boutons, groupes = boutons) | PASS | tests Tab / Entrée |
| Tableau alternatif accessible, tri, noms accessibles | PASS | 51 lignes, `aria-sort`, 0 contrôle sans nom |
| Mobile (Pixel 7) sans défilement horizontal | PASS | 0 px |
| Dégradation sans WebGL | PASS | message de repli, aperçu de la planche, tableau et fiches utilisables |
| Lien direct vers une fiche (`?the=T51`) | PASS | |
| Budget de téléchargement | PASS | premier affichage ≈ 5,2 Mo hors PDF (relief JPEG 0,8 Mo, MapLibre ≈ 0,8 Mo, GeoJSON simplifiés) ; PDF 7,7 Mo à la demande |
| Aucun secret, aucun contenu fictif dans le build | PASS | recherche d’e-mails / clés : seuls « tokens » (jetons de design) |
| Valeurs et sources identiques au PDF | PASS | même `atlas.json` |
| Audit d’accessibilité outillé (axe, lecteur d’écran réel) | NON TESTÉ | contrôles automatisés maison seulement |
| Déploiement GitHub Pages réel | PASS | autorisé par Léo le 2026-11-30 ; run Actions 46410781912 : build, 40/40 tests Playwright et déploiement réussis ; https://leosallanon.github.io/atlas-thes-chine/ et data/atlas.json répondent 200 |

## 5. Reproductibilité

| Contrôle | Statut | Preuve |
|---|---|---|
| Chaîne depuis la base (`./build.sh --from-db`) | PASS | exécutée le 2026-11-30 : code de sortie 0 en 2 min 06 s (base → PDF/SVG/PNG → données web → build → 40/40 tests → rapports) |
| Chaîne complète depuis zéro (`./build.sh`) | NON TESTÉ en une seule passe | chaque étape 00–05 a été exécutée séparément pendant la production ; pas de relance intégrale (≈ 30–60 min de téléchargement) |
| Données brutes avec empreintes | PASS | `data/raw_manifest.sha256` (82 fichiers) ; `00_fetch_sources.sh` les vérifie |
| Versions figées | PASS | `requirements.txt`, `web/package-lock.json` (MapLibre 5.24.0, Playwright 1.63.0), Node 22 |
| Code et données séparés, licences distinctes | PASS | `LICENSE` (MIT), `LICENSE-DATA.md` (CC BY 4.0) |

## Écarts et limites

- **Précision des lieux** : 7 villages ou bourgs (Longjing, Dongshan, Mengding, Liubao, Tongmu, Lishan, Fenghuang) sont représentés au niveau de la ville ou du xian faute de coordonnées sourcées ; la précision affichée va de 5 à 60 km.
- **Durées longues** : aucune étude consultée ne couvre plus de 16 ans ; les classes 5–6 ne sont pas validées.
- **Natural Earth** pris sur la branche master (VERSION 5.2.0-pre) : empreintes consignées, mais la branche peut évoluer.
- **Köppen** : période de référence (1986–2010) et licence de redistribution de la grille à confirmer.
- **Site** : relief à ≈ 2 km/pixel, flou au-delà du zoom 7 ; les étiquettes de villes sont des marqueurs HTML sans gestion de collision (filtrées par zoom).
- **Référence JO** de l’accord UE–Chine (L 407 du 3.12.2020) à confirmer sur EUR-Lex (non joignable).

## Actions restantes

1. Épreuve d’impression A3.
2. Deuxième passe documentaire sur les lieux imprécis et les registres CNIPA (voir fin de `tea_audit.md`).
