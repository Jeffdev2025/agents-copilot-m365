---
name: raffinement-backlog
description: Raffiner le backlog d'équipe (Team Backlog Refinement) : qualité des stories, critères d'acceptation, découpage, estimation, ordre, préparation de l'équipe pour l'Iteration Planning et préparation du PO Sync de l'ART Sync. À utiliser quand l'utilisateur dit « raffinement », « backlog refinement », « stories prêtes », « nettoyer le backlog », « PO Sync », « préparer l'Iteration Planning », « grooming », « ordre du backlog ».
---

# Raffinement du backlog et PO Sync

## Rappels SAFe 6.0
Le **Team Backlog Refinement** est une activité continue (souvent une séance hebdomadaire) : définir les stories et critères d'acceptation, découper les stories trop grosses, estimer, ordonner avec les parties prenantes et l'équipe, retirer l'obsolète, repérer les enablers. Le **PO Sync** (dans l'ART Sync) aligne les POs et Product Management sur le contenu, les Features et le backlog de l'ART.

## Règles
- Ne présume pas de valeurs, d'estimations ni d'engagements : l'équipe estime ; le PO propose l'ordre.
- Rien n'est modifié dans un outil ; produis des listes, des tableaux et des brouillons « à valider ».

## Étapes
1. **Entrées** : backlog d'équipe (export), objectifs du PI, retours de l'Iteration Review et du System Demo, capacité prévue des 2 prochaines itérations (à confirmer).
2. **Contrôle qualité** : pour chaque story, vérifie (grille `references/qualite-stories.md`) : valeur claire, consommateur identifié, critères d'acceptation, contrat ou référence au contrat, erreurs et sécurité traitées, dépendances, taille tenable dans l'itération, lien avec la DoD.
3. **Écarts** : liste ce qui manque (sans présumer : « non démontré »), propose des questions à poser, et le découpage si trop gros (voir decoupage-features-enablers).
4. **Ordre** : propose l'ordre selon la valeur, le WSJF (voir priorisation-wsjf), les dépendances techniques et les objectifs du PI.
5. **Préparer la séance** : agenda minuté, stories à discuter (3 à 6), invités (architecte, consommateurs clés), entrées à lire à l'avance.
6. **Après la séance** : mise à jour consignée (changements, décisions, nouvelles questions), brouillon de compte rendu.
7. **Préparer le PO Sync** : état des Features de l'équipe, risques sur le contenu, besoins de clarification de Product Management, éléments de backlog à partager, décisions demandées ; brouillon de mise à jour (voir `references/qualite-stories.md`).
8. **Hygiène** : propose de fermer ou de fusionner les éléments sans activité depuis plusieurs PI (avec leurs sources) après validation du PO.

## Spécificités API
Contrôle la cohérence avec le contrat : exemples, codes d'erreur, version cible, annonces de dépréciation, consommateurs à informer.
