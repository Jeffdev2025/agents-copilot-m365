# Données à fournir et modèle de présentation

## Export minimal (CSV)
Identifiant | Titre | Type (feature, enabler, défaut, dette, story) | Équipe | Date de création | Date de début | Date de fin (terminé selon la DoD) | Date de mise en production | Statut | Étiquettes (API, version) | Valeur d'affaires planifiée / obtenue (objectifs du PI)

## Tableau de présentation
| Métrique | Valeur | Période | Échantillon (n) | Source / extraction | Lecture prudente | Question pour l'équipe |
|---|---|---|---|---|---|---|
| Flow Velocity | | | | | | |
| Flow Time (médiane, 85e centile) | | | | | | |
| Flow Load (WIP moyen) | | | | | | |
| Flow Efficiency | | | | | | |
| Flow Distribution | | | | | | |
| Flow Predictability | | | | | | |

## Modèle de lecture
« Sur [période], [n] éléments terminés (source : export du [date]). Le Flow Time médian est de [x] jours ; 85 % des éléments sont terminés en [y] jours ou moins. L'échantillon est [petit / suffisant]. Hypothèse à tester : [..]. »

## Mises en garde
- Une moyenne cache les écarts : privilégier médiane et 85e centile.
- Ne comparer deux équipes que si les types et les définitions sont comparables.
- Une métrique sans question n'est pas une conclusion.
