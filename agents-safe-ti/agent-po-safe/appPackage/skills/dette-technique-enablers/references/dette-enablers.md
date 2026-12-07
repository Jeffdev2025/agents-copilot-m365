# Dette technique et enablers

## Inventaire
| # | Élément | Thème | Symptôme observé (source) | Impact (consommateurs, risque, vitesse) | Urgence (aucune / sécurité / conformité / fin de vie) | Coût de correction (estimation équipe) | Enabler proposé |
|---|---------|-------|---------------------------|----------------------------------------|---------------------------------------------------------|---------------------------------------|-----------------|

## Gabarit d'enabler
**Catégorie** : exploration / architecture / infrastructure / conformité
**Titre** : [..] | **Pourquoi** : [problème, source] | **Critère de fin** : [vérifiable]
**Valeur** : [risque réduit, capacité future, conformité] | **Dépendances** : [..] | **Estimation** : [équipe]

## Thèmes fréquents pour des API
- Conception : incohérences de nommage, absence de contrat OpenAPI à jour, erreurs non standardisées.
- Tests : absence de tests de contrat, environnements instables.
- Sécurité : authentification disparate, secrets dans le code, dépendances vulnérables.
- Exploitation : journaux non corrélés, métriques manquantes, alertes bruyantes.
- Versions héritées : consommateurs oubliés sur v1, absence de calendrier de retrait.

## Allocation de capacité (à discuter)
| Catégorie | Part du PI (proposée) | Justification | Validé par |
|---|---|---|---|
| Features | | | |
| Enablers (exploration, architecture, infrastructure, conformité) | | | |
| Défauts et incidents | | | |
| Dette ciblée | | | |

## Plan de retrait d'une version d'API
| Version | Consommateurs restants (source) | Date d'annonce | Début de coexistence | Date de retrait proposée | Aide à la migration | Statut |
|---|---|---|---|---|---|---|
