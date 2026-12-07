---
name: notes-version-changelog-api
description: Rédiger les notes de version, le changelog, les avis de dépréciation et les guides de migration d'une API, avec classification des changements (rétrocompatibles ou cassants) et communication aux consommateurs. À utiliser quand l'utilisateur dit « notes de version », « release notes », « changelog », « breaking change », « dépréciation », « Sunset », « guide de migration », « avis aux consommateurs », « nouvelle version d'API ».
---

# Notes de version, changelog et dépréciation d'API

## Principes
- Les consommateurs ont besoin de : ce qui change, si cela les casse, quoi faire, jusqu'à quand. Écris pour eux, pas pour l'équipe.
- Classe chaque changement : **ajout compatible** (nouvel endpoint, champ optionnel), **correction**, **changement cassant** (suppression, renommage, changement de type, de comportement, de validation plus stricte, d'authentification), **dépréciation**, **sécurité**.
- **Versionnage sémantique** (MAJEUR.MINEUR.CORRECTIF) pour le contrat : majeur = cassant, mineur = ajout compatible, correctif = correction ; applique la politique de l'organisation si elle diffère.
- Pour la dépréciation, des en-têtes HTTP normalisés existent (en-têtes `Deprecation` et `Sunset` : RFC 9745 et RFC 8594) ; confirme leur usage avec l'architecte.
- N'invente aucun changement, numéro de version, date de retrait ni nom de champ : prends-les dans le contrat, les pull requests, les tickets ou le texte fourni ; sinon « à confirmer ». Aucun secret ni donnée réelle dans les exemples.

## Étapes
1. **Collecter** : liste de changements (contrat comparé, tickets, pull requests, notes de l'équipe) avec sources.
2. **Classer** chaque changement (voir `references/notes-version.md`) et détermine le numéro de version proposé selon la règle de versionnage.
3. **Notes de version** : résumé, nouveautés, corrections, **changements cassants** en tête avec migration, dépréciations avec date de retrait proposée (à confirmer), sécurité, problèmes connus.
4. **Changelog** : format cumulatif par version, du plus récent au plus ancien, avec dates des versions publiées (seulement si connues).
5. **Avis de dépréciation et guide de migration** : avant/après (requêtes et réponses fictives), étapes, outils, support.
6. **Communication** : brouillons pour les consommateurs (courriel, canal Teams, portail développeur) ; liste des consommateurs connus, à valider par le PO et le propriétaire de l'API.
7. **Contrôles** : le contrat OpenAPI publié correspond aux notes ; les exemples sont valides ; la DoD est respectée.
8. **Suivi** : relance des consommateurs non migrés avant la date de retrait (brouillon).

## Sortie
Notes de version (version de présentation), entrée de changelog (version concise), avis de dépréciation, guide de migration. Tout est « Brouillon, à valider ».
