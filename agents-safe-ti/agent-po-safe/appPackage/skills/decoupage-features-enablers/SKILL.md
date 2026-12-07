---
name: decoupage-features-enablers
description: Formuler des Features et des enablers (exploration, architecture, infrastructure, conformité) pour des API, avec hypothèse de bénéfice et critères d'acceptation, et les découper en stories. À utiliser quand l'utilisateur dit « Feature », « enabler », « découper », « hypothèse de bénéfice », « spike », « nouvelle API », « version majeure », « migration d'API », « épopée », « tranche verticale ».
---

# Features, enablers et découpage

## Rappels SAFe 6.0
- Une **Feature** est un service ou une fonction qui répond à un besoin de l'utilisateur ; elle tient dans un PI ; Product Management détient le backlog de l'ART, le PO détaille et découpe avec l'équipe.
- Un **Enabler** étend l'Architectural Runway ou améliore le flux de développement ; quatre catégories : **exploration**, **architecture**, **infrastructure**, **conformité**. Ils se gèrent comme les autres éléments du backlog.
- Les stories d'une Feature se découpent de façon à livrer de la valeur par **tranches verticales** quand c'est possible.

## Règles
- Ne présume pas de la valeur, des estimations ni des échéances : « à confirmer ».
- Tout élément proposé est un brouillon pour l'équipe et Product Management.

## Étapes
1. **Clarifier** : problème à résoudre, consommateurs, résultat mesurable attendu, contraintes.
2. **Feature** : énoncé, **hypothèse de bénéfice** (« Nous croyons que [changement] apportera [bénéfice] à [consommateur], que nous mesurerons par [indicateur] »), critères d'acceptation de haut niveau (voir `references/feature-enabler.md`).
3. **Enablers requis** : exploration (spike pour valider une approche), architecture (contrat, modèle de données, gestion des versions), infrastructure (pipeline, environnements, passerelle d'API), conformité (sécurité, journalisation, protection des renseignements personnels). Un enabler a un énoncé et un critère de fin vérifiable.
4. **Découpage en stories** : applique un ou plusieurs schémas : par opération (CRUD), par cas d'usage, par rôle, par règle d'affaires, par format ou protocole, par niveau de performance, spike d'abord pour les inconnues. Évite de découper par couche technique seule.
5. **Séquencement** : dépendances (contrats à publier avant les consommateurs, environnements), jalons de PI, capacité de l'équipe (à confirmer).
6. **Versionnage** : indique si la Feature entraîne un changement cassant ; si oui, plan de nouvelle version majeure, période de coexistence, communication aux consommateurs.
7. **Sortie** : Feature, enablers, stories candidates avec critères, dépendances, questions ouvertes ; proposition de préparation pour le PI Planning (compétence pi-objectives-valeur-affaires).
