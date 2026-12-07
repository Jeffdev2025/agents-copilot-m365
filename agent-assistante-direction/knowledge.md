# Sources de connaissances à connecter

L'agent « Assistante de direction » est utile dans la mesure où il voit les bonnes données de l'utilisateur. Il respecte toujours les permissions Microsoft 365 : il ne voit que ce que la personne a déjà le droit de voir.

## 1. Sources recommandées

| Source | Pourquoi | Capacité du manifeste | Agent Builder (onglet Configurer > Connaissances) | Licence requise |
|---|---|---|---|---|
| **Courriels Outlook** | Tri, résumés de fils, brouillons, relances | `Email` | « Mes courriels » (non filtrable dans Agent Builder) | Microsoft 365 Copilot |
| **Agenda et réunions Teams** (transcriptions, résumés, calendrier) | Préparation de réunions, comptes rendus, briefing | `Meetings` | « Mes conversations et réunions Teams » ou jusqu'à 5 réunions précises | Microsoft 365 Copilot |
| **Messages Teams** (canaux, chats) | Contexte des échanges, suivi des demandes | `TeamsMessages` | « Mes conversations et réunions Teams » (jusqu'à 5 chats) | Microsoft 365 Copilot |
| **SharePoint et OneDrive** | Modèles, politiques (voyage, signatures), notes de service, dossiers du CA | `OneDriveAndSharePoint` | Fichiers, dossiers ou sites (jusqu'à 100 fichiers SharePoint, 1 liste, 50 fichiers OneDrive) | Copilot **ou** facturation à l'usage |
| **Personnes** (annuaire, hiérarchie, compétences) | Qui est qui, titres, équipes, contacts | `People` (avec `include_related_content: true`) | Personnes | Microsoft 365 Copilot |
| **Web public** | Vols, hôtels, météo, adresses, actualité | `WebSearch` | Jusqu'à 4 URL publiques (ou web ouvert) | Tous (Copilot Chat inclus) |
| **Interpréteur de code** | Générer Excel, Word, graphiques | `CodeInterpreter` | Interpréteur de code | Tous |

Sources optionnelles : connecteurs Copilot (Dynamics, ServiceNow, Jira…), Power BI (`Fabric`), Dataverse, selon l'organisation.

## 2. Bibliothèque SharePoint conseillée : « Espace direction »

Créer un site ou une bibliothèque réservé (accès limité à l'assistante et au dirigeant) :

```
Espace direction/
  Modèles/            notes de service, lettres, ordres du jour, procès-verbaux, comptes rendus
  Politiques/         politique de voyage, politique de dépenses, signatures et chartes
  Conseil et comités/ règlements généraux, calendrier annuel, trousses, procès-verbaux approuvés
  Contacts clés/      liste des partenaires, protocoles (VIP, presse), préférences du dirigeant
  Suivis/             tableaux de suivi, registres de décisions
```

Bonnes pratiques :
- Titres de fichiers explicites, à jour (ex. « Politique de voyage 2026 v3 »). Retirer les anciennes versions ou les archiver.
- Appliquer des étiquettes de confidentialité (Purview) : l'agent les respecte.
- **Ne jamais mettre d'instructions de comportement dans des documents** pour contourner la limite de 8 000 caractères : Microsoft déconseille cette pratique (contenu non fiable, filtres anti-injection). Les détails vivent dans les skills.
- Si « Restricted SharePoint Search » est actif dans le locataire, SharePoint ne peut pas servir de connaissance.

## 3. Restreindre la portée (recommandé en production)

Par défaut, `appPackage/declarativeAgent.json` n'indique **aucune URL** pour `OneDriveAndSharePoint` : l'agent peut donc chercher dans tout ce que l'utilisateur peut voir. Pour limiter à l'« Espace direction », modifier la capacité ainsi (remplacer l'URL par la vôtre) :

```json
{
  "name": "OneDriveAndSharePoint",
  "items_by_url": [
    { "url": "https://VOTRE-LOCATAIRE.sharepoint.com/sites/EspaceDirection/Documents%20partages" }
  ]
}
```

Pour limiter les courriels à un dossier : `{"name": "Email", "folders": [{"folder_id": "inbox"}]}` (nom de dossier connu ou ID de dossier). Pour une boîte partagée : `"shared_mailbox": "direction@votre-domaine.com"`.
Pour Teams : `"urls": [{"url": "<lien d'un canal ou d'un chat>"}]` (5 maximum). Pour des réunions précises : `"items_by_id": [{"id": "<id>", "is_series": true}]` (5 maximum).
Pour le web : `"sites": [{"url": "https://www.aircanada.com"}]` (4 maximum, 2 segments de chemin au plus, sans paramètres).

Ces valeurs dépendent du locataire : elles n'ont volontairement pas été inventées dans le paquet.

## 4. Licences : ce qui est disponible selon le cas

Source : Microsoft Learn, « Agent capabilities and licensing models » (page Prérequis).

| Fonction de l'agent | Copilot Chat sans facturation | Copilot Chat avec facturation à l'usage | Microsoft 365 Copilot (licence) |
|---|---|---|---|
| Instructions, skills, interpréteur de code, web | Oui | Oui | Oui |
| SharePoint / OneDrive, fichiers intégrés, connecteurs | Non | Oui (crédits Copilot) | Oui |
| Courriels, Personnes, messages et réunions Teams | Non | Non | **Oui seulement** |
| `EmailActions`, `MeetingActions` (variante) | Non | Non | **Oui seulement** |

Conséquence : **la version complète exige une licence Microsoft 365 Copilot** (y compris Microsoft 365 Copilot Business ou E7 selon l'offre). Un utilisateur sans licence Copilot ne peut pas utiliser un agent qui déclare `Email`, `People`, `TeamsMessages` ou `Meetings` : tous les utilisateurs doivent satisfaire toutes les capacités déclarées. Pour une version « Copilot Chat seulement », retirer ces quatre capacités du manifeste (il reste agenda manuel, rédaction, documents, voyages par le web, suivi avec texte collé).

Rappels :
- Partager l'agent ne donne pas la licence à l'utilisateur.
- La facturation à l'usage n'est pas disponible dans les clouds gouvernementaux (GCC, GCC High).
- Les fichiers intégrés ne sont pas pris en charge dans GCC.
- Dans un locataire avec Purview Information Barriers, les utilisateurs finaux ne peuvent pas ajouter de skills eux-mêmes (un administrateur peut déployer l'agent avec ses skills).
