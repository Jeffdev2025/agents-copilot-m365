# Données et modèles

## Export de flux (CSV)
ID | Titre | Type (Feature, Enabler, Défaut, Dette) | Équipe | Date d'entrée dans le flux | Date de début | Date de fin | Date de mise en production | Statut | Étiquette API (nom, version) | PI

## Objectifs du PI (CSV)
PI | Équipe | Objectif | Engagé (oui, non) | Valeur d'affaires prévue (1-10) | Valeur d'affaires obtenue (1-10 ou %, attribuée par les Business Owners)

## Tableau de bord (modèle)
| Métrique | Valeur | Période | n | Source (extraction) | Lecture prudente |
|---|---|---|---|---|---|
| Flow Distribution (Features / Enablers / Défauts / Dette) | | | | | |
| Flow Velocity | | | | | |
| Flow Time (médiane ; 85e centile) | | | | | |
| Flow Load (moyenne) | | | | | |
| Flow Efficiency | | | | | |
| Flow Predictability / ART Predictability Measure (%) | | | | | |

## Calcul de l'ART Predictability Measure (exemple fictif de méthode)
Équipe A : engagé prévu 8 + 6 ; obtenu 8 + 4 ; non engagé prévu 5, obtenu 5 → numérateur 8+4+5 = 17 ; dénominateur 8+6 = 14 → 121 % (peut dépasser 100 %). Ces chiffres illustrent la méthode ; ne les utilisez jamais comme données réelles.

## Questions pour l'ART
- Que révèle la répartition des types de travail sur la dette et les enablers ?
- Où le travail attend-il le plus (revue de contrat, environnement, déploiement) ?
- Quels objectifs non engagés ont été atteints, et pourquoi ?
