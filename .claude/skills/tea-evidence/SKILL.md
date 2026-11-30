---
name: tea-evidence
description: Audit des noms, familles, origines, lieux, conservation et maturation des thés de la liste client ; modèle de données et traçabilité scientifique.
---
# Procédure de vérification des thés
Lire THE_INPUT.md. Attribuer un ID à chaque entrée/profil avant de normaliser. Conserver les variantes et classes d'âge originales ; ne fusionner que les vrais synonymes, avec correspondance explicite (pas les profils jeune/vieilli). Distinguer cultivar, produit, région, style et procédé. Vérifier les alias et hanzi si utilisés.

Pour chaque affirmation, chercher des preuves adaptées : indication géographique ou institution/agronomie pour l'origine ; gazetteer et source locale pour la géométrie ; études de conservation et transformation pour le vieillissement. Les sources doivent réellement soutenir l'affirmation, pas seulement parler du même thé. Préférer les documents primaires et deux sources indépendantes en cas de doute. Consigner citation courte, URL/DOI, date, pages/section, nature de preuve, limites, confiance et éventuelles contradictions. Vérifier les coordonnées par rapprochement administratif et une deuxième source si possible. Indiquer point représentatif vs lieu exact, transformation vs culture vs commerce. Jamais de polygone supposé.

Conserver `age_original`, `age_reviewed` (nullable), `age_kind`, `storage_conditions`, `age_evidence_status`. Statuts proposés : étayé pour le contexte précis, indicatif, contesté, non documenté. Ne jamais déduire une durée d'une tradition de collection, une date de péremption d'une durée sensorielle, ou une maturation favorable de l'âge seul. Un vieux lot et une catégorie ne sont pas interchangeables. Les âges >30 ans et pic 15–30 ans exigent un niveau de preuve particulièrement rigoureux ; à défaut signaler hypothèse. Jasmin : parfumage possiblement différent de l'origine de la feuille. Cas à examiner : Jin Xuan (cultivar), Ying Hong 9, Hunan Hong, Heng/Hengzhou, Liu An, Qing Zhuan, Kang Zhuan, thé tibétain, sheng/shu et origines multiples. Ne pas inventer de résultats.

Sorties : tables teas, places, tea_place, claims, sources ; audit par entrée d'origine et rapport des corrections. Valider que chaque ligne fournie est représentée, y compris les profils redondants intentionnels. Tout champ inconnu = null + explication publique si pertinent.
