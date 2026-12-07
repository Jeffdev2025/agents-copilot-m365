# Suggestions de démarrage (conversation starters)

Maximum autorisé par le schéma v1.9 : **12**. Cet agent en propose **10**.

Agent Builder : onglet **Configurer** > **Suggestions de démarrage** > ajouter une par une (titre + message).
Manifeste : déjà inclus dans `appPackage/declarativeAgent.json` (`conversation_starters`).

| # | Titre | Message | Dépend de |
|---|-------|---------|-----------|
| 1 | Story pour une API | Écris une story avec critères d'acceptation en Gherkin et fragment OpenAPI pour [besoin du consommateur] sur l'API [nom]. | — |
| 2 | Codes d'erreur d'un endpoint | Propose les codes et le corps d'erreur (problem details) pour l'endpoint [méthode et chemin], avec les cas à tester. | — |
| 3 | Découper une Feature | Découpe la Feature [titre] en enablers et en stories (tranches verticales) avec une hypothèse de bénéfice. | — |
| 4 | Prioriser avec WSJF | Prépare la grille WSJF pour ces éléments de backlog et propose un ordre à discuter avec l'équipe. | — |
| 5 | Raffiner le backlog | Contrôle la qualité des stories de l'export ci-joint et indique celles qui ne sont pas prêtes pour l'Iteration Planning. | — |
| 6 | PI Objectives de l'équipe | Rédige un brouillon de PI Objectives SMART (engagés et non engagés) pour le PI [n], sans valeur d'affaires. | — |
| 7 | Dette technique | Fais l'inventaire de notre dette technique à partir de ces notes, formule des enablers et propose un arbitrage à discuter. | — |
| 8 | Notes de version | Rédige les notes de version et l'entrée de changelog de l'API [nom] version [x.y.z] à partir de cette liste de changements. | — |
| 9 | Plan de retrait d'une version | Prépare l'avis de dépréciation et le guide de migration pour retirer la version [x] de l'API [nom]. | Email |
| 10 | Préparer l'Iteration Review | Prépare l'Iteration Review de l'itération [n] : vérification d'acceptation, script de démo d'API et grille de feedback. | — |

Les crochets `[...]` sont à remplacer par l'utilisateur avant l'envoi.
« Dépend de » : le starter n'est affiché que si la capacité est présente dans l'agent.
