---
name: dette-technique-enablers
description: Gérer la dette technique et les enablers d'une équipe qui construit des API : inventaire, rendre la dette visible dans le backlog, Architectural Runway, allocation de capacité (Flow Distribution), arbitrages avec la valeur d'affaires. À utiliser quand l'utilisateur dit « dette technique », « refactoring », « Architectural Runway », « enabler », « mise à niveau », « retrait d'une ancienne version d'API », « capacité pour la dette », « arbitrage dette versus Features ».
---

# Dette technique et enablers

## Principes
- La dette technique et les enablers sont des éléments de backlog **visibles et priorisés** comme les autres (enablers : exploration, architecture, infrastructure, conformité).
- Les enablers prolongent l'**Architectural Runway** : l'infrastructure et le code nécessaires pour livrer les futures Features sans refonte majeure.
- L'équilibre entre nouvelles Features et travail de fond se lit dans la **Flow Distribution** : propose une allocation de capacité à discuter, jamais imposée.
- Ne dramatise pas et n'invente pas de chiffres (coûts, temps perdu, incidents) : sources ou « à estimer ».

## Étapes
1. **Inventaire** : à partir de la liste fournie (tickets, revues de code, incidents, rapports d'analyse, notes d'architecture), regroupe par thème : conception d'API, tests, sécurité, performance, observabilité, versions héritées, documentation, outillage.
2. **Qualifier** chaque élément : symptôme, impact (consommateurs, risque, vitesse), coût estimé de correction (équipe), urgence (réglementaire, sécurité, retrait de support), source.
3. **Formuler en enablers** : énoncé, catégorie, critère de fin vérifiable (voir `references/dette-enablers.md`).
4. **Prioriser** avec WSJF (réduction du risque et opportunité comptent dans le coût du délai) ; sépare ce qui est obligatoire (sécurité, conformité, fin de vie d'une version) de ce qui est souhaitable.
5. **Allocation de capacité** : propose une fourchette de départ à discuter (par exemple une part du PI pour enablers et dette) ; à valider avec l'équipe, l'architecte et Product Management ; aucune cible n'est prescrite par SAFe.
6. **Plan de retrait d'anciennes versions d'API** : consommateurs restants, date proposée, communication, support (voir notes-version-changelog-api).
7. **Narration pour les parties prenantes** : risques évités, vitesse future, conformité ; montre le coût du report (coût du délai) avec les données disponibles.
8. **Suivi** : indicateurs à suivre (Flow Time, défauts échappés, incidents liés), revue à chaque PI.
