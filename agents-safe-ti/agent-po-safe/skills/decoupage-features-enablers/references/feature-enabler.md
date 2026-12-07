# Gabarits

## Feature
**Titre** : [..] | **Équipe(s)** : [..] | **PI visé** : [..]
**Énoncé** : [une phrase]
**Hypothèse de bénéfice** : Nous croyons que [changement] apportera [bénéfice] à [consommateur d'API], mesuré par [indicateur et seuil, à confirmer].
**Critères d'acceptation (haut niveau)** : [3 à 6 puces vérifiables]
**Enablers liés** : [..] | **Dépendances** : [..] | **Hors périmètre** : [..]
**Questions ouvertes** : [..]

## Enabler
**Catégorie** : exploration / architecture / infrastructure / conformité
**Titre** : [..] | **Énoncé** : [pourquoi, pour quelle Feature ou quel risque]
**Critère de fin** : [vérifiable, ex. contrat approuvé et publié, pipeline de tests de contrat en production]
**Estimation** : [équipe] | **Dépendances** : [..]

## Schémas de découpage (rappel)
| Schéma | Exemple API |
|---|---|
| Par opération | Lire, créer, modifier, supprimer une ressource |
| Par cas d'usage | Consultation par un client, mise à jour par un agent |
| Par règle d'affaires | Validation des adresses, limites par client |
| Par format / protocole | JSON puis export CSV ; REST puis webhooks |
| Par performance | Version simple, puis pagination, puis cache |
| Spike | Valider l'approche de sécurité ou de versionnage |

## Exemple d'enablers pour une API
- Exploration : essai de passerelle d'API avec limitation de débit (spike).
- Architecture : décision sur le versionnage et la dépréciation.
- Infrastructure : pipeline de tests de contrat automatisé, environnement de test isolé.
- Conformité : journalisation d'audit et masquage des données personnelles.
