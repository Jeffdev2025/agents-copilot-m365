---
name: redaction-stories-api
description: Rédiger des user stories et des critères d'acceptation pour des API : Gherkin (français), fragment de contrat OpenAPI, codes et corps d'erreur, versionnage, pagination, sécurité, idempotence, tests de contrat. À utiliser quand l'utilisateur dit « écris la story », « critères d'acceptation », « Gherkin », « contrat OpenAPI », « endpoint », « codes d'erreur », « version de l'API », « pagination », « story pour un consommateur d'API ».
---

# Rédaction de stories et critères d'acceptation pour API

## Principes
- Une story d'API livre une **valeur pour un consommateur** (développeur d'une autre équipe, application cliente, partenaire), pas une tâche technique ; sinon c'est un enabler (voir decoupage-features-enablers).
- Approche **contract-first** : le contrat OpenAPI est la référence ; les critères d'acceptation en sont dérivés ; les tests de contrat le vérifient.
- Une story tient dans une itération ; si elle est trop grosse, découpe-la (par opération, par cas d'usage, par règle d'affaires, par format, par rôle).
- N'invente aucun nom de champ, route, règle d'affaires ni valeur de sécurité d'une API existante : lis le contrat fourni, sinon pose la question ou marque « hypothèse ». Aucun secret ni donnée personnelle réelle dans les exemples.

## Étapes
1. **Cadrer** : consommateur (qui), besoin (quoi), valeur (pourquoi), API et version existantes, Feature parent, contraintes (sécurité, performance, conformité).
2. **Énoncé** : « En tant que [consommateur], je veux [capacité], afin de [valeur] » (gabarit `references/gabarit-story-api.md`).
3. **Contrat** : produis le fragment OpenAPI (chemin, méthode, paramètres, corps, réponses, schémas, exemples) ; indique la rétrocompatibilité : ajout compatible ou changement cassant.
4. **Critères d'acceptation en Gherkin** (« # language: fr ») : cas nominal, validation (400 ou 422), authentification et autorisation (401, 403), ressource inexistante (404), conflit (409), limitation de débit (429), erreur serveur (5xx), idempotence si pertinent.
5. **Erreurs** : propose un corps d'erreur standardisé (format « problem details » : RFC 9457, `application/problem+json`) avec `type`, `title`, `status`, `detail`, `instance` et, au besoin, des extensions ; aligne-toi sur la convention de l'organisation si elle existe.
6. **Versionnage** : règle par défaut proposée : changements compatibles dans la même version, changements cassants dans une nouvelle version majeure avec annonce et période de coexistence ; indique la décision à prendre avec l'architecte.
7. **Non-fonctionnel** : performance cible (à confirmer), limites de débit, pagination (curseur recommandé pour de grands ensembles), journalisation et corrélation, sécurité (authentification, autorisation, validation des entrées).
8. **Tests et DoD** : tests de contrat, tests d'intégration, documentation et exemples ; lien avec la Definition of Done de l'équipe.
9. **Dépendances** : consommateurs touchés, équipes à avertir (compétence notes-version-changelog-api pour la communication).
10. **Sortie** : story, Gherkin, fragment OpenAPI, liste de questions ouvertes. « Brouillon, à valider par l'équipe ».
