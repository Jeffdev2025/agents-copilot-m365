# Matrice de dépendances (ART Planning Board)

| # | Fournisseur (équipe) | Consommateur (équipe) | Quoi (API, contrat, env.) | Version (source) | Jalon / itération | Type | Criticité | Confirmé par (date) | Statut | Risque (ROAM) |
|---|---------------------|-----------------------|---------------------------|------------------|-------------------|------|-----------|--------------------|--------|---------------|

Types : Contrat OpenAPI | Version | Environnement | Donnée | Sécurité | Composant. Criticité : Bloquante | Risque | Information. Statut : Confirmée | À confirmer | En retard | Livrée.

## Registre des changements d'API
| API | Changement | Compatible ? (oui, non) | Version cible | Consommateurs touchés | Annonce | Coexistence | Retrait | Source |
|---|---|---|---|---|---|---|---|---|

Règle de départ à adapter : un changement non rétrocompatible exige une nouvelle version majeure, une annonce écrite aux consommateurs connus, et une période de coexistence définie par le propriétaire de l'API.

## Vue par itération (texte)
Itération 1 : [Fournisseur A] publie le contrat v2 → [Consommateur B] démarre.
Itération 2 : ...

## Brouillon de relance
Objet : Confirmation de jalon – [API] v[x.y] – [itération]
Bonjour [Prénom], l'équipe [consommateur] dépend de [élément] au plus tard le [date] pour [Feature / objectif]. Pouvez-vous confirmer la date et l'état ? Sans confirmation avant le [date], nous signalerons le risque à l'ART Sync.
(Brouillon, à valider.)
