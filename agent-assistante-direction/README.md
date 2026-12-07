# Agent « Assistante de direction » (Microsoft 365 Copilot / Copilot Studio)

Agent déclaratif complet, en français, prêt à importer. Construit le 6 décembre 2026 d'après la documentation Microsoft Learn de novembre 2026 (manifeste d'agent déclaratif v1.9, manifeste d'application 1.29, skills d'agent).

Commencer par **GUIDE-INSTALLATION.md**.

| Fichier / dossier | Rôle |
|---|---|
| `instructions.md` | Instructions à coller (6 411 caractères, limite 8 000) |
| `skills/` | 8 skills (dossier + SKILL.md + modèles) : source |
| `skills-zips/` | Un .zip par skill, pour Agent Builder (SKILL.md à la racine du zip) |
| `conversation-starters.md` | 10 suggestions de démarrage (limite 12) |
| `knowledge.md` | Sources à connecter, portée, licences |
| `appPackage/` | Paquet d'application : manifest.json, declarativeAgent.json, icônes, skills |
| `assistante-direction.zip` | Paquet à téléverser (administrateur, Teams, Agents Toolkit) |
| `variantes/` | Variante avec `EmailActions` et `MeetingActions` (écriture dans la boîte et l'agenda) |
| `tools/build.py` | Régénère le paquet et le valide (schémas officiels) |
| `_schemas/` | Schémas JSON officiels téléchargés pour la validation hors ligne |
