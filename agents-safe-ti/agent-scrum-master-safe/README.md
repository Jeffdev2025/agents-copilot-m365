# Agent « Scrum Master SAFe (API) » (Microsoft 365 Copilot / Copilot Studio)

Assistant du Scrum Master/Team Coach SAFe d'une équipe TI qui construit des API : prépare et facilite Iteration Planning, Team Sync, Refinement, Iteration Review et rétrospective, lit les métriques de flux à partir de vos exports, suit les obstacles et les risques (ROAM), tient la Definition of Done des API (contrat OpenAPI, tests de contrat, sécurité, documentation) et prépare le PI Planning de l'équipe. Il propose, vous validez : aucun envoi sans votre accord, aucune métrique inventée.

Agent déclaratif en français, prêt à importer, pour une organisation TI qui construit des API (SAFe 6.0). Commencer par **GUIDE-INSTALLATION.md**.

| Fichier / dossier | Rôle |
|---|---|
| `instructions.md` | Instructions à coller (6 146 caractères, limite 8 000) |
| `skills/` | 8 skills (dossier + SKILL.md + modèles) : source |
| `skills-zips/` | Un .zip par skill pour Agent Builder (SKILL.md à la racine du zip) |
| `conversation-starters.md` | 10 suggestions de démarrage (limite 12) |
| `knowledge.md` | Sources à connecter, connecteurs Jira / Azure DevOps / Confluence, licences |
| `appPackage/` | Paquet d'application : manifest.json, declarativeAgent.json, icônes, skills |
| `scrum-master-safe.zip` | Paquet à téléverser (administrateur, Teams, Agents Toolkit) |
| `variantes/` | Variante avec `EmailActions` et `MeetingActions` |
| `agent.json` | Configuration source (noms, capacités, suggestions) lue par le script |
| `tools/build.py` | Régénère le paquet et le valide (schémas officiels + contrôle strict) |
| `_schemas/` | Schémas JSON officiels pour la validation hors ligne |

## Skills
| Skill | Rôle |
|---|---|
| `coach-sync-communications` | Préparer la mise à jour de l'équipe pour le Coach Sync (Scrum Masters/Team Coaches de l'ART), rédiger des comptes rendus et des courriels pour l'équipe, le Product Owner, le RTE et les parties prenantes |
| `coaching-equipe` | Coacher une équipe SAFe : pratiques SAFe Scrum et SAFe Team Kanban, auto-organisation, santé de l'équipe, conflits, qualité intégrée, limites du WIP, pratiques techniques pour les API |
| `definition-of-done-api` | Construire, relire et faire appliquer la Definition of Done (DoD) d'une équipe qui livre des API : contrat OpenAPI, tests de contrat, sécurité, documentation, observabilité, versionnage et compatibilité |
| `facilitation-evenements-iteration` | Préparer et faciliter les événements d'itération d'une équipe SAFe : Iteration Planning, Team Sync (mêlée quotidienne), Team Backlog Refinement et Iteration Review |
| `gestion-obstacles` | Suivre les obstacles (impediments) et les risques d'une équipe SAFe, qualifier les risques avec ROAM et décider de l'escalade au Coach Sync ou à l'ART Sync |
| `metriques-flux-equipe` | Lire et présenter les métriques de flux d'une équipe SAFe (Flow Distribution, Flow Velocity, Flow Time, Flow Load, Flow Efficiency, Flow Predictability) à partir d'exports Jira ou Azure DevOps |
| `preparation-pi-planning-equipe` | Préparer une équipe SAFe au PI Planning : capacité par itération, stories de départ, Feature(s) et enablers, dépendances et risques, brouillon des PI Objectives de l'équipe (engagés ou non engagés), plan de l'équipe pour l'Innovation and Planning (IP) Iteration |
| `retrospective-amelioration` | Préparer et animer l'Iteration Retrospective d'une équipe SAFe et transformer les constats en actions d'amélioration (improvement stories) |
