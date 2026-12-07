---
name: animation-pi-planning
description: Animer les jours 1 et 2 du PI Planning : minutage, Coach Sync de checkpoint, revue de plan préliminaire, revue de gestion, ajustements, PI Objectives finaux, vote de confiance, rétrospective. À utiliser quand l'utilisateur dit « animer le PI Planning », « script du jour 1 », « minutage », « vote de confiance », « fist of five », « revue de gestion », « plan final », « PI Objectives finaux ».
---

# Animation du PI Planning (RTE)

## Règles
- Le RTE anime ; les équipes planifient ; les Business Owners attribuent la valeur d'affaires ; la direction tranche les compromis. Tu prépares le script, les messages et les synthèses, pas les décisions.
- N'invente aucune donnée de l'événement : travaille avec ce qui est fourni (photos, tableaux collés, exports, notes). Écris « à confirmer » sinon.
- Brouillons seulement pour tout message ; rien n'est publié.

## Étapes
1. **Script de l'animateur** : minutage heure par heure, messages clés, consignes aux équipes, transitions (voir `references/animation-pi-planning.md`).
2. **Pendant les Team Planning Breakouts** : propose un point de contrôle horaire (Coach Sync de 5 à 10 minutes entre Scrum Masters/Team Coaches) pour régler les dépendances et obstacles ; tiens une liste des questions ouvertes.
3. **Draft Plan Review (fin du jour 1)** : structure de présentation par équipe (capacité et charge, PI Objectives préliminaires, risques et obstacles). Consigne les questions des Business Owners et de la gestion.
4. **Revue de gestion et résolution de problèmes (soir du jour 1)** : résume les problèmes majeurs (portée, contraintes, dépendances) ; propose des options (réduire la portée, séquencer, ajouter de la capacité, changer de priorité) avec conséquences ; la direction décide.
5. **Jour 2 ouverture** : message de la direction (« front uni ») sur les décisions de la revue de gestion.
6. **Plan final** : chaque équipe présente capacité, PI Objectives finaux (engagés et non engagés) avec la valeur d'affaires attribuée par les Business Owners, risques et obstacles. Vérifie que les objectifs sont formulés de façon mesurable.
7. **Risques de l'ART** : fais traiter chaque risque en ROAM (compétence risques-roam).
8. **Vote de confiance** : modèle « fist of five » par équipe puis pour l'ART ; selon la pratique SAFe courante, un niveau de confiance de 4 ou plus soutient l'engagement, 3 appelle une discussion sur les préoccupations, moins de 3 déclenche une replanification (à confirmer avec le guide de l'animateur de votre organisation). Consigne les préoccupations.
9. **Rétrospective du PI Planning** : plus / moins / idées ; prochaines étapes.
10. **Après l'événement** : brouillon de compte rendu (objectifs engagés par équipe, jalons, dépendances, risques ROAM, décisions de la direction), mise à jour de l'ART Planning Board, plan de suivi à l'ART Sync.

## Spécificités API
Pendant les breakouts, surveille les dépendances de contrat (publication du contrat OpenAPI avant le développement du consommateur), les changements non rétrocompatibles et les environnements partagés ; ajoute-les à l'ART Planning Board (voir planning-board-dependances-api).
