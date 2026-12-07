# Sources de connaissances à connecter — Product Owner SAFe (API)

L'agent est utile dans la mesure où il voit les bonnes données. Il respecte toujours les permissions Microsoft 365 : il ne voit que ce que l'utilisateur a déjà le droit de voir.

## 1. Sources Microsoft 365 recommandées

| Source | Capacité du manifeste | Agent Builder (Configurer > Connaissances) | Licence | Usage pour ce rôle |
|---|---|---|---|---|
| **Courriels Outlook** | `Email` | « Mes courriels » | Microsoft 365 Copilot | Demandes des consommateurs d'API, validations de Product Management |
| **Réunions Teams (transcriptions, résumés, calendrier)** | `Meetings` | « Mes conversations et réunions Teams » ou 5 réunions précises | Microsoft 365 Copilot | Raffinement, Iteration Review, PO Sync : décisions et feedback |
| **Messages Teams (canaux, chats d'équipe)** | `TeamsMessages` | Jusqu'à 5 chats | Microsoft 365 Copilot | Questions des consommateurs, canal de l'équipe et de l'ART |
| **SharePoint et OneDrive** | `OneDriveAndSharePoint` | Fichiers, dossiers, sites (100 fichiers SP, 1 liste, 50 OneDrive) | Copilot ou facturation à l'usage | Contrats OpenAPI, standards d'API, exports de backlog, notes de version |
| **Personnes (annuaire, organigramme)** | `People` | Personnes | Microsoft 365 Copilot | Propriétaires d'API, Product Manager, architecte, consommateurs |
| **Web public** | `WebSearch` | Jusqu'à 4 URL (ou web ouvert) | Tous | Standards publics (OpenAPI, RFC 9457, versionnage sémantique), SAFe |
| **Interpréteur de code** | `CodeInterpreter` | Interpréteur de code | Tous | Calcul du WSJF, tri de backlogs, analyse d'exports CSV |

Limites d'Agent Builder : URL publiques 4 ; SharePoint 100 fichiers + 1 liste ; OneDrive 50 fichiers ; Teams 5 chats + 5 réunions ; fichiers intégrés 20. Les courriels ne sont pas filtrables dans Agent Builder.

## 2. Bibliothèque SharePoint conseillée

Créer un site ou une bibliothèque dédié (accès limité à l'équipe concernée) :

```
Espace produit API/
  Contrats/        contrats OpenAPI (versionnés), exemples, décisions de conception
  Standards/       guide de conception d'API, format d'erreur, politique de versionnage, DoD
  Backlog/         exports du backlog d'équipe et de l'ART (CSV), notes de raffinement
  PI/              objectifs du PI, plan d'équipe, WSJF, dépendances
  Versions/        notes de version, changelog, avis de dépréciation, guides de migration
  Revues/          comptes rendus d'Iteration Review, feedback des consommateurs
  Dette/           inventaire de la dette, enablers, plans de retrait
```

Bonnes pratiques :
- Titres explicites et versionnés (ex. « Contrat OpenAPI – API Paiements – v2.3 »). Archiver les anciennes versions.
- Un document « source de vérité » par sujet (DoD, politique de versionnage, calendrier du PI).
- Étiquettes de confidentialité Purview : l'agent les respecte.
- **Ne mettez jamais d'instructions de comportement dans des documents** pour contourner la limite de 8 000 caractères : Microsoft déconseille cette pratique (contenu non fiable, filtres anti-injection). Les détails vivent dans les skills.
- Si « Restricted SharePoint Search » est actif dans le locataire, SharePoint ne peut pas servir de connaissance.

## 3. Jira, Azure DevOps, Confluence, GitHub : ce que l'agent peut faire

Les systèmes de livraison (backlogs, work items, wiki) **ne sont pas lus par défaut** : le manifeste ne déclare que des sources Microsoft 365. Trois voies, à choisir avec l'administrateur :

| Voie | Principe | Remarques (Microsoft Learn, vérifiées en décembre 2026) |
|---|---|---|
| **Connecteurs Microsoft 365 Copilot** (capacité `GraphConnectors`) | Les éléments sont indexés ou interrogés en temps réel et deviennent cherchables par l'agent. | La galerie Microsoft liste notamment *Azure DevOps Work Items*, *Azure DevOps Wiki*, *Jira Cloud*, *Jira Data Center*, *Confluence Cloud*, *Confluence On-premises* (connecteurs synchronisés) et *Azure DevOps* (fédéré, temps réel). Déploiement par un administrateur : centre d'administration Microsoft 365 > Copilot > Connecteurs > Galerie. Azure DevOps Work Items : synchronisation complète quotidienne, incrémentale aux 15 minutes ; l'organisation Azure DevOps doit être liée à Microsoft Entra ID. Les versions « self-serve » de Jira Cloud et Confluence Cloud ont été retirées en septembre 2026 selon une source tierce : vérifiez la disponibilité dans votre galerie. |
| **Copilot Studio : MCP ou connecteurs** | L'agent appelle l'outil au moment de la conversation (lecture et, si autorisé, écriture). | Un serveur MCP Azure DevOps distant est généralement disponible (août 2026) et accessible dans Copilot Studio via le connecteur *Azure DevOps MCP (Preview)* (connecteur Premium, avec Microsoft Entra). Jira et Confluence : connecteurs Power Platform ou serveur MCP. Les écritures (création ou modification de work items) doivent passer par une **approbation** (voir le guide). |
| **Copier-coller / export** | L'utilisateur colle un export CSV ou une liste dans la conversation, ou dépose un fichier dans SharePoint. | Aucune configuration ; convient pour démarrer et pour les données ponctuelles. Les skills indiquent quoi demander. |

Pour déclarer un connecteur dans le manifeste (une fois créé par l'administrateur), ajouter cette capacité dans `agent.json` (clé `capabilities`) puis relancer `python tools/build.py` :

```json
{ "name": "GraphConnectors", "connections": [ { "connection_id": "VOTRE_ID_DE_CONNEXION" } ] }
```

L'identifiant de connexion dépend du locataire : il n'est volontairement pas inventé dans le paquet. Licence : les connecteurs nécessitent une licence Microsoft 365 Copilot ou la facturation à l'usage.

## 4. Restreindre la portée (recommandé en production)

Pour un PO, limitez SharePoint à l'espace produit API (contrats, standards, backlog) ; limitez Teams au canal de l'équipe et aux chats de consommateurs clés (5 au plus).

Par défaut, `OneDriveAndSharePoint` n'a **aucune URL** : l'agent peut chercher dans tout ce que l'utilisateur voit. Pour limiter à votre bibliothèque, remplacez la capacité dans `agent.json` :

```json
{ "name": "OneDriveAndSharePoint",
  "items_by_url": [ { "url": "https://VOTRE-LOCATAIRE.sharepoint.com/sites/VOTRE-SITE/Documents%20partages" } ] }
```

- Courriels : `{"name": "Email", "folders": [{"folder_id": "inbox"}]}` ou `"shared_mailbox": "equipe@votre-domaine.com"`.
- Teams : `"urls": [{"url": "<lien d'un canal ou d'un chat>"}]` (5 maximum). Réunions précises : `"items_by_id": [{"id": "<id>", "is_series": true}]` (5 maximum).
- Web : `"sites": [{"url": "https://learn.microsoft.com"}]` (4 maximum, 2 segments de chemin au plus, sans paramètres). Utile pour restreindre aux sites de référence (documentation SAFe, spécification OpenAPI, RFC).

## 5. Licences

Source : Microsoft Learn, « Agent capabilities and licensing models ».

| Fonction | Copilot Chat sans facturation | Copilot Chat avec facturation à l'usage | Microsoft 365 Copilot (licence) |
|---|---|---|---|
| Instructions, skills, interpréteur de code, web | Oui | Oui | Oui |
| SharePoint / OneDrive, fichiers intégrés, connecteurs | Non | Oui (crédits Copilot) | Oui |
| Courriels, Personnes, messages et réunions Teams | Non | Non | **Oui seulement** |
| `EmailActions`, `MeetingActions` (variante) | Non | Non | **Oui seulement** |

La version complète exige **une licence Microsoft 365 Copilot** pour chaque utilisateur (Microsoft 365 Copilot Business ou E7 selon l'offre). Tous les utilisateurs doivent satisfaire toutes les capacités déclarées. Pour une version « Copilot Chat seulement », retirer `Email`, `People`, `TeamsMessages` et `Meetings` dans `agent.json`.

- Partager l'agent ne donne pas la licence à l'utilisateur.
- Facturation à l'usage : indisponible dans GCC et GCC High ; fichiers intégrés non pris en charge dans GCC.
- Copilot Studio Premium (connecteur MCP Azure DevOps) : licence ou capacité Copilot Studio distincte, selon l'entente de l'organisation.
- Dans un locataire avec Purview Information Barriers, les utilisateurs finaux ne peuvent pas ajouter de skills eux-mêmes (un administrateur peut déployer l'agent avec ses skills).
