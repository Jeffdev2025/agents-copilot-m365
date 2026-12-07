---
name: risques-roam
description: Constituer et suivre le registre des risques d'un ART SAFe et les traiter avec ROAM (Resolved, Owned, Accepted, Mitigated), puis escalader. À utiliser quand l'utilisateur dit « ROAM », « risques du PI », « registre de risques », « risque ART », « atténuer un risque », « risque d'une dépendance d'API », « escalade de risque ».
---

# Risques et ROAM (RTE)

## Principes
- Les risques sont relevés pendant le PI Planning (par équipe, puis pour l'ART) et réévalués à chaque ART Sync.
- **ROAM** : **Resolved** (réglé, l'événement ne se produira plus ou n'est plus pertinent), **Owned** (une personne est responsable de trouver une solution), **Accepted** (consciemment accepté, sans plan), **Mitigated** (un plan réduit la probabilité ou l'impact).
- La décision de classer un risque revient aux équipes et à la direction concernée ; tu proposes avec justification.
- N'invente ni probabilité ni impact chiffrés : demande les hypothèses ou marque « à évaluer ».

## Étapes
1. **Collecter** les risques (PI Planning, ART Sync, rétros, contrats d'API, incidents, courriels) avec leur source.
2. **Formuler** : « Si [cause], alors [conséquence] pour [objectif du PI / Feature] ». Un risque, un propriétaire.
3. **Évaluer** : probabilité et impact (H/M/B) selon l'échelle de l'organisation ; lien avec les PI Objectives ou les jalons de l'ART Planning Board.
4. **Proposer un classement ROAM** avec raison :
   - Resolved si la cause est supprimée (par exemple contrat publié).
   - Owned si une personne cherche une solution (nom et date).
   - Accepted si le coût d'agir dépasse l'impact (décision écrite).
   - Mitigated si un plan existe (actions, dates, indicateur).
5. **Tableau** selon `references/registre-risques-art.md`, trié par exposition.
6. **Risques API typiques** : retard de publication de contrat, changement non rétrocompatible tardif, environnement de test instable, dépendance externe, dette de sécurité, charge de support aux consommateurs.
7. **Revue à l'ART Sync** : ce qui a changé, ce qui stagne, ce qu'il faut escalader (brouillon de message, à valider).
8. **Fermeture** : à la fin du PI, indique les risques réalisés ou évités pour l'Inspect and Adapt.
