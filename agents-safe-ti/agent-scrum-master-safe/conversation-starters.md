# Suggestions de démarrage (conversation starters)

Maximum autorisé par le schéma v1.9 : **12**. Cet agent en propose **10**.

Agent Builder : onglet **Configurer** > **Suggestions de démarrage** > ajouter une par une (titre + message).
Manifeste : déjà inclus dans `appPackage/declarativeAgent.json` (`conversation_starters`).

| # | Titre | Message | Dépend de |
|---|-------|---------|-----------|
| 1 | Préparer l'Iteration Planning | Prépare l'Iteration Planning de l'itération [n] : agenda minuté, entrées à vérifier et brouillon d'invitation. | — |
| 2 | Préparer la rétro | Propose un format de rétrospective pour l'itération [n] en tenant compte de nos obstacles récents. | — |
| 3 | Lire nos métriques de flux | Analyse l'export de flux ci-joint (Flow Time, Load, Distribution, Velocity, Efficiency) et pose-moi trois questions pour l'équipe. | — |
| 4 | Registre des obstacles | Mets à jour le registre des obstacles à partir de mes notes et indique ce qu'il faut escalader au Coach Sync. | — |
| 5 | Revoir notre DoD d'API | Compare notre Definition of Done à une DoD d'API standard (contrat OpenAPI, tests de contrat, sécurité, documentation) et propose trois améliorations. | — |
| 6 | Préparer le PI Planning de l'équipe | Prépare notre PI Planning : capacité par itération, dépendances, risques et brouillon de PI Objectives. | — |
| 7 | Mise à jour du Coach Sync | Prépare la mise à jour de mon équipe pour le Coach Sync à partir de nos objectifs d'itération et de nos obstacles. | — |
| 8 | Compte rendu de réunion | Fais le compte rendu de ma dernière réunion d'équipe avec les décisions et les actions. | — |
| 9 | Courriel de coordination | Rédige un brouillon de courriel à l'équipe [nom] pour coordonner la publication de la version [x.y] de l'API [nom]. | Email |
| 10 | Plan de coaching | Propose un plan de coaching de 4 semaines pour améliorer notre flux de travail, avec une expérience à la fois. | — |

Les crochets `[...]` sont à remplacer par l'utilisateur avant l'envoi.
« Dépend de » : le starter n'est affiché que si la capacité est présente dans l'agent.
