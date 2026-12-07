# Suggestions de démarrage (conversation starters)

Maximum autorisé par le schéma v1.9 : **12**. Cet agent en propose **10**.

Dans Agent Builder : onglet **Configurer** > **Suggestions de démarrage** > ajouter une par une (titre + message).
Dans le manifeste : déjà inclus dans `appPackage/declarativeAgent.json` (`conversation_starters`).

| # | Titre | Message | Dépend de |
|---|-------|---------|-----------|
| 1 | Briefing du jour | Prépare mon briefing d'aujourd'hui : agenda, courriels prioritaires et actions en retard. | — |
| 2 | Trier mes courriels | Trie mes courriels reçus depuis hier et indique ce qui est urgent, à déléguer ou à planifier. | Email |
| 3 | Préparer une réunion | Prépare ma prochaine réunion : participants, contexte, documents à lire et questions à poser. | — |
| 4 | Trouver un créneau | Propose trois créneaux pour une réunion d'une heure cette semaine avec [nom]. | — |
| 5 | Compte rendu | Fais le compte rendu de ma dernière réunion Teams avec les décisions et les actions. | — |
| 6 | Relances | Quelles actions sont en retard ou en attente d'une réponse ? Prépare les brouillons de relance. | — |
| 7 | Préparer un déplacement | Prépare un déplacement à [ville] du [date] au [date] : options de vols, hôtels, itinéraire et budget. | WebSearch |
| 8 | Brouillon de réponse | Rédige un brouillon de réponse au dernier courriel de [nom]. | Email |
| 9 | Note de service | Rédige une note de service sur [sujet] destinée à [public]. | — |
| 10 | Conseil d'administration | Prépare l'ordre du jour et la trousse de documents du prochain conseil d'administration. | — |

Les crochets `[nom]`, `[ville]`, `[date]` sont à remplacer par l'utilisateur avant l'envoi.
« Dépend de » : le starter n'est affiché que si la capacité (Email, WebSearch) est présente dans l'agent.
