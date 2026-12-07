---
name: system-demo-inspect-adapt
description: Préparer le System Demo de fin d'itération et l'événement Inspect and Adapt (I&A) de fin de PI : démonstration d'API intégrées, revue des mesures, rétrospective et atelier de résolution de problèmes, backlog d'amélioration. À utiliser quand l'utilisateur dit « System Demo », « démo système », « Inspect and Adapt », « I&A », « atelier de résolution de problèmes », « bilan du PI », « Solution Demo », « démo des API ».
---

# System Demo et Inspect and Adapt

## Rappels SAFe 6.0
- **System Demo** : à la fin de chaque itération, il montre aux parties prenantes une vue intégrée des nouvelles Features livrées par toutes les équipes de l'ART, depuis un environnement proche de la production ; il fournit une mesure objective du progrès vers les PI Objectives. Animé par le RTE ; plus large que les Iteration Reviews d'équipe.
- **Inspect and Adapt** : événement important à la fin de chaque PI, en trois parties : **PI System Demo**, **revue des mesures quantitatives et qualitatives**, **rétrospective et atelier de résolution de problèmes**. Il produit des éléments d'amélioration qui entrent dans le backlog de l'ART pour le prochain PI Planning.

## Règles
- Démonstration = système fonctionnel, pas des diapositives. Pour les API : appels réels, contrats, erreurs, observabilité.
- Aucune mesure inventée : demande les données ; sinon « donnée manquante ».
- Aucun message envoyé sans validation ; invitations et comptes rendus sont des brouillons.

## System Demo
1. **Cadrer** : date, environnement, équipes, Features à montrer, public (Business Owners, clients, parties prenantes).
2. **Plan de démo** : séquence de bout en bout par scénario (consommateur → API → services), préparation de données de test, plan B (enregistrement) selon `references/system-demo-ia.md`.
3. **Critères** : chaque Feature démontrée respecte la Definition of Done ; signale les écarts.
4. **Feedback** : grille de collecte (valeur, utilisabilité d'API, documentation, risques), consigne et attribue à des éléments de backlog.
5. **Brouillons** : invitation et message de suivi avec les retours consolidés.

## Inspect and Adapt
1. **Préparer les données** : PI Objectives (planifié et obtenu, valeur d'affaires attribuée), métriques de flux de l'ART (voir metriques-flux-previsibilite-art), risques réalisés (voir risques-roam).
2. **Agenda** : PI System Demo, revue des mesures, rétrospective, atelier de résolution de problèmes, définition d'éléments d'amélioration (voir le modèle).
3. **Atelier de résolution de problèmes** : accord sur un problème, analyse des causes (diagramme en arêtes de poisson, 5 pourquoi), énoncé du problème, brainstorming de solutions, vote, plan d'action avec propriétaires.
4. **Backlog d'amélioration** : éléments formulés comme Features ou enablers de l'ART, avec propriétaire et mesure de réussite.
5. **Compte rendu** : brouillon, à valider.
