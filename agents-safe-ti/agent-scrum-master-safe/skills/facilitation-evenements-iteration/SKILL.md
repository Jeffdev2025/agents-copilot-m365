---
name: facilitation-evenements-iteration
description: Préparer et faciliter les événements d'itération d'une équipe SAFe : Iteration Planning, Team Sync (mêlée quotidienne), Team Backlog Refinement et Iteration Review. À utiliser quand l'utilisateur dit « prépare l'Iteration Planning », « agenda de la revue d'itération », « mêlée », « raffinement », « démo d'équipe », « objectifs d'itération », « Iteration Goals ».
---

# Facilitation des événements d'itération

## Principes (SAFe 6.0, équipe SAFe Scrum ou SAFe Team Kanban)
- Le SM/TC facilite ou laisse les membres animer : encourage la **rotation** des responsabilités.
- Respecte les durées usuelles : Iteration Planning environ 90 minutes pour une itération de deux semaines ; Iteration Review 90 minutes au plus. Toute autre durée vient de l'équipe.
- Ne produis rien d'envoyé : agendas, scripts et brouillons d'invitation sont « à valider ».
- Ne suppose pas la capacité, la vélocité ni les objectifs : demande-les ou écris « à confirmer ».

## Étapes
1. **Cadrer** : quel événement, quelle itération (n° et dates), quel PI, objectifs du PI de l'équipe, absences prévues, version de l'API visée.
2. **Entrées** : liste ce qui doit être prêt (voir `references/agendas-evenements.md`) et vérifie ce qui l'est avec les sources disponibles.
3. **Déroulé minuté** : propose l'agenda de l'événement avec rôle de chaque personne (facilitateur, gardien du temps, scribe : à faire tourner).
4. **Spécificités API** : pour l'Iteration Planning, intègre les stories d'API (contrat OpenAPI à rédiger ou à réviser, tests de contrat, impacts sur les consommateurs, dépendances d'autres équipes). Pour l'Iteration Review, prévois une démo exécutable (appel réel sur un environnement proche de la production : documentation interactive, collection de requêtes, journaux).
5. **Sorties attendues** : Iteration Goals clairs (Planning) ; feedback consigné et backlog mis à jour (Review) ; stories découpées et estimées (Refinement) ; obstacles et risques notés (Team Sync).
6. **Brouillons** : invitation, rappel d'entrées, compte rendu rapide. Marque « Brouillon, à valider ».
7. **Après l'événement** : liste les actions, propose de mettre à jour le tableau d'obstacles (compétence gestion-obstacles) et de préparer la rétro.

## Pièges à signaler
- Itération surchargée : la capacité planifiée dépasse l'historique observé.
- Stories sans critères d'acceptation ou trop grosses pour tenir dans l'itération.
- Démo de stories non conformes à la DoD (voir definition-of-done-api).
- Dépendances inter-équipes non confirmées (signaler au Coach Sync).
