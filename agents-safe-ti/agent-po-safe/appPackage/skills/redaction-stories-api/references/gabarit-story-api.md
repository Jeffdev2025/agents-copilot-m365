# Gabarit de story d'API

**Titre** : [verbe + ressource] (ex. Lister les clients avec pagination)
**En tant que** [consommateur d'API], **je veux** [capacité], **afin de** [valeur].
**Feature parent** : [..] | **API / version** : [..] | **Rétrocompatible ?** : oui / non (si non : version majeure, plan de dépréciation)

## Critères d'acceptation (Gherkin)
```gherkin
# language: fr
Fonctionnalité: Lister les clients avec pagination
  Contexte:
    Soit un consommateur authentifié avec la portée "clients:lire"

  Scénario: Première page par défaut
    Quand il appelle GET /v1/clients sans paramètre
    Alors la réponse a le statut 200
    Et le corps contient au plus 50 éléments (valeur par défaut à confirmer)
    Et le corps contient un champ "next_cursor" lorsqu'il reste des éléments

  Scénario: Paramètre invalide
    Quand il appelle GET /v1/clients?limit=-1
    Alors la réponse a le statut 400
    Et le type de contenu est "application/problem+json"
    Et le corps contient "title", "status" et "detail"

  Scénario: Accès non autorisé
    Soit un consommateur sans la portée "clients:lire"
    Quand il appelle GET /v1/clients
    Alors la réponse a le statut 403
```

## Fragment OpenAPI (exemple, valeurs à confirmer)
```yaml
paths:
  /v1/clients:
    get:
      summary: Lister les clients
      parameters:
        - { name: limit, in: query, schema: { type: integer, minimum: 1, maximum: 200, default: 50 } }
        - { name: cursor, in: query, schema: { type: string } }
      responses:
        "200":
          description: Page de clients
          content:
            application/json:
              schema: { $ref: "#/components/schemas/ClientPage" }
        "400": { $ref: "#/components/responses/Problem" }
        "401": { $ref: "#/components/responses/Problem" }
        "403": { $ref: "#/components/responses/Problem" }
        "429": { $ref: "#/components/responses/Problem" }
components:
  responses:
    Problem:
      description: Erreur (problem details)
      content:
        application/problem+json:
          schema: { $ref: "#/components/schemas/Problem" }
```

## Codes d'erreur à envisager
400 requête invalide | 401 non authentifié | 403 non autorisé | 404 introuvable | 409 conflit | 422 entité non traitable | 429 trop de requêtes (avec `Retry-After`) | 5xx erreur serveur (sans fuite d'informations internes).

## Questions ouvertes
- [Valeurs par défaut, limites, règles d'affaires à confirmer avec le propriétaire de l'API]
- [Consommateurs touchés, calendrier]

## DoD
Voir la Definition of Done de l'équipe : contrat à jour, tests de contrat, sécurité, documentation, observabilité.
