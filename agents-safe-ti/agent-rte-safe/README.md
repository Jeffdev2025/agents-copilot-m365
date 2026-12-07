# Agent « RTE SAFe (API) » (Microsoft 365 Copilot / Copilot Studio)

Assistant du Release Train Engineer SAFe d'un ART TI qui construit des API : prépare et anime le PI Planning, tient l'ART Planning Board et les dépendances inter-équipes (versions, changements non rétrocompatibles), gère les risques en ROAM, prépare l'ART Sync (PO Sync et Coach Sync), le System Demo et l'Inspect and Adapt, suit les métriques de flux et la prévisibilité de l'ART, et rédige les rapports pour les parties prenantes. Il propose, vous validez : aucun envoi sans votre accord, aucune métrique inventée.

Agent déclaratif en français, prêt à importer, pour une organisation TI qui construit des API (SAFe 6.0). Commencer par **GUIDE-INSTALLATION.md**.

| Fichier / dossier | Rôle |
|---|---|
| `instructions.md` | Instructions à coller (6 032 caractères, limite 8 000) |
| `skills/` | 8 skills (dossier + SKILL.md + modèles) : source |
| `skills-zips/` | Un .zip par skill pour Agent Builder (SKILL.md à la racine du zip) |
| `conversation-starters.md` | 10 suggestions de démarrage (limite 12) |
| `knowledge.md` | Sources à connecter, connecteurs Jira / Azure DevOps / Confluence, licences |
| `appPackage/` | Paquet d'application : manifest.json, declarativeAgent.json, icônes, skills |
| `rte-safe.zip` | Paquet à téléverser (administrateur, Teams, Agents Toolkit) |
| `variantes/` | Variante avec `EmailActions` et `MeetingActions` |
| `agent.json` | Configuration source (noms, capacités, suggestions) lue par le script |
| `tools/build.py` | Régénère le paquet et le valide (schémas officiels + contrôle strict) |
| `_schemas/` | Schémas JSON officiels pour la validation hors ligne |

## Skills
| Skill | Rôle |
|---|---|
| `animation-pi-planning` | Animer les jours 1 et 2 du PI Planning : minutage, Coach Sync de checkpoint, revue de plan préliminaire, revue de gestion, ajustements, PI Objectives finaux, vote de confiance, rétrospective |
| `art-sync-coach-sync` | Préparer et animer l'ART Sync, qui combine le PO Sync et le Coach Sync : agenda, progrès vers les PI Objectives, obstacles, dépendances, risques, escalades, décisions |
| `metriques-flux-previsibilite-art` | Calculer et présenter les métriques de flux de l'ART (Flow Distribution, Velocity, Time, Load, Efficiency, Predictability) et l'ART Predictability Measure à partir des PI Objectives (valeur d'affaires prévue et obtenue) |
| `planning-board-dependances-api` | Tenir l'ART Planning Board (anciennement program board) et gérer les dépendances inter-équipes d'API : fournisseurs et consommateurs, versions, changements non rétrocompatibles (breaking changes), jalons de contrat, environnements partagés |
| `preparation-pi-planning` | Préparer le PI Planning d'un ART SAFe 6 |
| `rapports-parties-prenantes` | Rédiger les rapports et communications du RTE pour les Business Owners, la direction, les Product Managers, les équipes et les consommateurs d'API : statut du PI, avancement, risques, décisions demandées, bulletins, notes de version agrégées, invitations |
| `risques-roam` | Constituer et suivre le registre des risques d'un ART SAFe et les traiter avec ROAM (Resolved, Owned, Accepted, Mitigated), puis escalader |
| `system-demo-inspect-adapt` | Préparer le System Demo de fin d'itération et l'événement Inspect and Adapt (I&A) de fin de PI : démonstration d'API intégrées, revue des mesures, rétrospective et atelier de résolution de problèmes, backlog d'amélioration |
