# Agent « Product Owner SAFe (API) » (Microsoft 365 Copilot / Copilot Studio)

Assistant du Product Owner SAFe d'une équipe TI qui construit des API : rédige des stories avec critères d'acceptation en Gherkin et fragments OpenAPI (erreurs, versionnage), découpe Features et enablers, priorise avec WSJF, raffine le backlog et prépare le PO Sync, formule les PI Objectives, gère la dette technique, écrit les notes de version et avis de dépréciation et prépare l'Iteration Review. Il propose, vous validez : aucun envoi sans votre accord, aucune valeur d'affaires inventée.

Agent déclaratif en français, prêt à importer, pour une organisation TI qui construit des API (SAFe 6.0). Commencer par **GUIDE-INSTALLATION.md**.

| Fichier / dossier | Rôle |
|---|---|
| `instructions.md` | Instructions à coller (6 318 caractères, limite 8 000) |
| `skills/` | 8 skills (dossier + SKILL.md + modèles) : source |
| `skills-zips/` | Un .zip par skill pour Agent Builder (SKILL.md à la racine du zip) |
| `conversation-starters.md` | 10 suggestions de démarrage (limite 12) |
| `knowledge.md` | Sources à connecter, connecteurs Jira / Azure DevOps / Confluence, licences |
| `appPackage/` | Paquet d'application : manifest.json, declarativeAgent.json, icônes, skills |
| `po-safe.zip` | Paquet à téléverser (administrateur, Teams, Agents Toolkit) |
| `variantes/` | Variante avec `EmailActions` et `MeetingActions` |
| `agent.json` | Configuration source (noms, capacités, suggestions) lue par le script |
| `tools/build.py` | Régénère le paquet et le valide (schémas officiels + contrôle strict) |
| `_schemas/` | Schémas JSON officiels pour la validation hors ligne |

## Skills
| Skill | Rôle |
|---|---|
| `decoupage-features-enablers` | Formuler des Features et des enablers (exploration, architecture, infrastructure, conformité) pour des API, avec hypothèse de bénéfice et critères d'acceptation, et les découper en stories |
| `dette-technique-enablers` | Gérer la dette technique et les enablers d'une équipe qui construit des API : inventaire, rendre la dette visible dans le backlog, Architectural Runway, allocation de capacité (Flow Distribution), arbitrages avec la valeur d'affaires |
| `notes-version-changelog-api` | Rédiger les notes de version, le changelog, les avis de dépréciation et les guides de migration d'une API, avec classification des changements (rétrocompatibles ou cassants) et communication aux consommateurs |
| `pi-objectives-valeur-affaires` | Formuler les PI Objectives de l'équipe (SMART, engagés ou non engagés) pour le PI Planning, les relier aux Features et à la valeur d'affaires, et suivre planifié versus obtenu |
| `priorisation-wsjf` | Prioriser des Features, enablers ou stories avec WSJF (Weighted Shortest Job First) : coût du délai (valeur utilisateur ou affaires, criticité dans le temps, réduction du risque ou opportunité) divisé par la taille de la tâche, en estimation relative |
| `raffinement-backlog` | Raffiner le backlog d'équipe (Team Backlog Refinement) : qualité des stories, critères d'acceptation, découpage, estimation, ordre, préparation de l'équipe pour l'Iteration Planning et préparation du PO Sync de l'ART Sync |
| `redaction-stories-api` | Rédiger des user stories et des critères d'acceptation pour des API : Gherkin (français), fragment de contrat OpenAPI, codes et corps d'erreur, versionnage, pagination, sécurité, idempotence, tests de contrat |
| `revue-iteration-feedback` | Préparer l'Iteration Review du Product Owner : revue des Iteration Goals, démo d'API, stories terminées selon la Definition of Done, collecte et traitement du feedback des parties prenantes, mise à jour du backlog |
