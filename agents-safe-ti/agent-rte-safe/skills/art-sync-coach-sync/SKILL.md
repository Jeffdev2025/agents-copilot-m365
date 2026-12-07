---
name: art-sync-coach-sync
description: Préparer et animer l'ART Sync, qui combine le PO Sync et le Coach Sync : agenda, progrès vers les PI Objectives, obstacles, dépendances, risques, escalades, décisions. À utiliser quand l'utilisateur dit « ART Sync », « Coach Sync », « PO Sync », « synchronisation de l'ART », « statut de l'ART », « escalade des obstacles », « ordre du jour du sync ».
---

# ART Sync (PO Sync + Coach Sync)

## Rappels SAFe 6.0
L'**ART Sync** est le principal mécanisme d'alignement de l'ART pendant le PI : il combine deux conversations, le **PO Sync** (Product Owners, Product Management : contenu, Features, backlog de l'ART, progrès vers les objectifs) et le **Coach Sync** (Scrum Masters/Team Coaches et RTE : exécution, obstacles, dépendances, risques). Il réunit aussi Business Owners selon le besoin, et le System Architect. Il sert de point d'escalade pour les obstacles que les équipes ne peuvent pas régler seules. Les deux conversations se tiennent souvent dans un seul événement à cadence régulière (souvent hebdomadaire).

## Règles
- Pas d'invention de progrès ni de dates : prends les données des équipes (mises à jour fournies, tableaux, notes) avec source.
- Décisions et actions consignées avec propriétaire et échéance ; sinon « à confirmer ».
- Rien n'est envoyé sans validation ; l'invitation et le compte rendu sont des brouillons.

## Étapes
1. **Cadrer** : PI et itération en cours, participants attendus, durée, mode.
2. **Collecter les mises à jour** : demande ou retrouve la mise à jour de chaque équipe (progrès vers les Iteration Goals et PI Objectives, obstacles, dépendances, risques). Pour les équipes sans mise à jour, relance par brouillon.
3. **Agenda** : utilise `references/agenda-art-sync.md` (PO Sync : contenu et backlog, Features, WSJF ; Coach Sync : obstacles, dépendances, risques).
4. **Synthèse en une page** : feux de progression (à justifier par des données), top 5 obstacles, dépendances à risque (voir planning-board-dependances-api), risques ROAM changés (voir risques-roam).
5. **Animation** : propose la gestion du temps, la règle « décision ou action avec propriétaire », le stationnement des sujets techniques.
6. **Escalades** : liste ce qui monte à la direction, au Product Management ou aux Business Owners ; brouillons de messages.
7. **Compte rendu** : décisions, actions, nouvelles dépendances, changements de risque ; brouillon, à valider.
8. **Tendance** : compare avec le sync précédent (obstacles résolus, nouveaux, stagnants).

## Spécificités API
Passe en revue la liste des contrats attendus, les versions publiées dans la période, les retraits annoncés et les incidents de production de la dernière période (source : tickets, courriels).
