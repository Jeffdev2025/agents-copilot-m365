# Suggestions de démarrage (conversation starters)

Maximum autorisé par le schéma v1.9 : **12**. Cet agent en propose **10**.

Agent Builder : onglet **Configurer** > **Suggestions de démarrage** > ajouter une par une (titre + message).
Manifeste : déjà inclus dans `appPackage/declarativeAgent.json` (`conversation_starters`).

| # | Titre | Message | Dépend de |
|---|-------|---------|-----------|
| 1 | Préparer le PI Planning | Prépare le PI Planning du PI [n] : liste de préparation (organisation, contenu, logistique), agenda sur 2 jours et brouillon d'invitation. | — |
| 2 | Script d'animation | Écris le script d'animation du jour 1 du PI Planning avec le minutage et les consignes aux équipes. | — |
| 3 | Dépendances d'API | À partir de ces notes, construis la matrice de dépendances inter-équipes (fournisseur, consommateur, version, jalon). | — |
| 4 | Changement d'API non rétrocompatible | Prépare le plan de coordination d'un changement non rétrocompatible de l'API [nom] : versionnage, annonce, coexistence et retrait. | — |
| 5 | Risques en ROAM | Classe ces risques en ROAM (Resolved, Owned, Accepted, Mitigated) avec une justification et un propriétaire à confirmer. | — |
| 6 | Préparer l'ART Sync | Prépare l'ART Sync de cette semaine (PO Sync et Coach Sync) : agenda, synthèse par équipe et escalades. | — |
| 7 | Plan du System Demo | Prépare le plan du System Demo de l'itération [n] avec un scénario d'API de bout en bout et une grille de feedback. | — |
| 8 | Préparer l'Inspect and Adapt | Prépare l'Inspect and Adapt du PI [n] : agenda, données à rassembler et atelier de résolution de problèmes. | — |
| 9 | Prévisibilité de l'ART | Calcule l'ART Predictability Measure et les métriques de flux à partir de l'export ci-joint, avec les mises en garde. | — |
| 10 | Rapport pour les Business Owners | Rédige un brouillon de rapport de statut du PI pour les Business Owners (objectifs, risques, décisions demandées). | Email |

Les crochets `[...]` sont à remplacer par l'utilisateur avant l'envoi.
« Dépend de » : le starter n'est affiché que si la capacité est présente dans l'agent.
