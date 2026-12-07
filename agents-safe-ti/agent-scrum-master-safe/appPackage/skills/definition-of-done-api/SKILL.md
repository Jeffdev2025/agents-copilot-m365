---
name: definition-of-done-api
description: Construire, relire et faire appliquer la Definition of Done (DoD) d'une équipe qui livre des API : contrat OpenAPI, tests de contrat, sécurité, documentation, observabilité, versionnage et compatibilité. À utiliser quand l'utilisateur dit « DoD », « definition of done », « critères de fin », « qualité intégrée », « une story d'API est-elle terminée », « checklist de livraison d'API », « contrat OpenAPI ».
---

# Definition of Done pour les API

## Principes
- La DoD est **choisie par l'équipe** (le SM/TC facilite). Les éléments ci-dessous sont des propositions à adapter aux normes de l'organisation ; si une norme interne existe (SharePoint), elle prévaut : cite-la.
- La DoD s'applique à chaque story ; une DoD plus large peut exister au niveau de la Feature, de l'ART (System Demo) ou de la mise en production.
- Une story non conforme à la DoD n'est pas démontrée comme terminée (Iteration Review) ; elle revient au backlog d'équipe.
- Qualité intégrée (built-in quality) : privilégie l'automatisation (pipeline CI/CD) sur la vérification manuelle.

## Étapes
1. **Partir de l'existant** : recherche la DoD actuelle, les normes d'API (guide de conception, versionnage, sécurité) et les incidents récents ; sinon, pars de `references/dod-api.md`.
2. **Adapter** avec l'équipe : pour chaque critère, indique « vérifiable par » (outil, revue, test) et « automatisé : oui, non, à venir ».
3. **Niveaux** : Story, Feature (ou Enabler), Livraison (production). Évite d'ajouter des critères que l'équipe ne peut pas tenir.
4. **Écarts** : à partir d'une story ou d'un pull request fournis, compare avec la DoD et liste les critères non démontrés (sans présumer de leur absence : écris « non démontré »).
5. **Amélioration** : propose 1 à 3 critères à ajouter ou à automatiser, liés à des obstacles ou à des défauts observés (source requise).
6. **Rendu** : DoD en tableau (critère, preuve attendue, automatisation, niveau) ; version courte affichable en salle ; brouillon d'annonce à l'équipe « à valider ».

## Vérifications API typiques (voir le modèle)
Contrat OpenAPI à jour et validé (lint), exemples fournis, codes d'erreur documentés (format de problème standard), tests de contrat côté fournisseur et consommateur, compatibilité ascendante vérifiée ou changement majeur annoncé, sécurité (authentification, autorisation, validation des entrées, secrets hors du code, contrôle selon les risques courants des API), journalisation et traçabilité, métriques et alertes, performance de base, documentation et notes de version, déploiement automatisé et retour arrière.
