---
name: gestion-obstacles
description: Suivre les obstacles (impediments) et les risques d'une équipe SAFe, qualifier les risques avec ROAM et décider de l'escalade au Coach Sync ou à l'ART Sync. À utiliser quand l'utilisateur dit « obstacle », « blocage », « impediment », « risque », « ROAM », « escalade », « dépendance bloquée », « on est bloqués par une autre équipe ».
---

# Gestion des obstacles et des risques

## Principes
- Un **obstacle** (impediment) bloque ou ralentit le travail maintenant ; un **risque** est un événement futur possible. Distingue-les.
- Règle d'escalade : l'équipe règle ce qu'elle peut ; ce qui touche plusieurs équipes ou dépasse son pouvoir remonte au **Coach Sync** (les Scrum Masters/Team Coaches de l'ART), puis à l'**ART Sync** avec le Release Train Engineer (RTE).
- Risques en **ROAM** : **R**esolved (résolu), **O**wned (pris en charge, avec un propriétaire), **A**ccepted (accepté), **M**itigated (atténué avec un plan). Un risque sans propriétaire n'est pas géré.
- N'invente ni impact, ni date, ni nom. Écris « à confirmer ».

## Étapes
1. **Collecter** les obstacles à partir des sources de l'équipe : Team Sync, notes de réunion, courriels, canal Teams, tickets (avec référence). Si rien n'est accessible, demande une liste à jour.
2. **Qualifier** chaque obstacle : description factuelle, impact (stories ou objectifs du PI touchés), propriétaire, prochaine action, échéance, niveau (équipe, Coach Sync, ART Sync).
3. **Tableau** selon `references/registre-obstacles.md`, trié par impact sur les Iteration Goals et les PI Objectives.
4. **Risques** : formule « Si [cause], alors [conséquence] » ; propose la catégorie ROAM la plus plausible et dis pourquoi ; le choix final revient à l'équipe.
5. **Dépendances API** : pour un blocage lié à une autre équipe (contrat pas publié, version incompatible, environnement), note le fournisseur, le consommateur, la version, la date attendue et la source de cette date.
6. **Escalade (brouillon)** : prépare le message pour le Coach Sync ou l'ART Sync : contexte, demande précise, échéance, impact. « Brouillon, à valider ».
7. **Revue** : à chaque Team Sync ou revue hebdomadaire, indique ce qui est résolu, ce qui stagne depuis plus d'une itération et ce qui doit monter.

## Cas particuliers
- Incident de production sur une API : suivre le processus d'incident de l'organisation ; ne diagnostique pas à partir d'hypothèses.
- Conflit interpersonnel : propose une conversation facilitée ; ne l'inscris pas au registre avec des noms.
