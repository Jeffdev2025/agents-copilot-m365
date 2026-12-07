---
name: planning-board-dependances-api
description: Tenir l'ART Planning Board (anciennement program board) et gérer les dépendances inter-équipes d'API : fournisseurs et consommateurs, versions, changements non rétrocompatibles (breaking changes), jalons de contrat, environnements partagés. À utiliser quand l'utilisateur dit « planning board », « program board », « dépendances », « API fournisseur consommateur », « breaking change », « version d'API », « calendrier de dépréciation », « matrice de dépendances ».
---

# ART Planning Board et dépendances d'API

## Principes
- L'**ART Planning Board** montre les Features, les jalons et les **dépendances** entre équipes par itération. Chaque dépendance a un fournisseur, un consommateur, un jalon et un état de confirmation.
- Pour les API : une dépendance est souvent un **contrat** (OpenAPI) publié avant que le consommateur ne démarre, une **version**, un **environnement** ou un **changement non rétrocompatible** à coordonner.
- N'invente aucune version ni aucune date : source obligatoire (contrat, ticket, réunion) ou « à confirmer ».
- Rien n'est envoyé ou modifié sans validation : tout message est un brouillon.

## Étapes
1. **Collecter** les dépendances depuis les PI Planning breakouts, les contrats d'API, les tickets et les courriels. Une ligne par dépendance (voir `references/matrice-dependances.md`).
2. **Qualifier** : type (contrat, version, environnement, donnée, sécurité, livraison de composant), criticité (bloquante, risque, informative), jalon et itération, confirmé par (nom, date).
3. **Compatibilité** : pour un changement d'API, classe-le (compatible : ajout de champ ou d'endpoint ; non rétrocompatible : suppression, renommage, changement de type ou de comportement, resserrement de validation) et propose une règle de versionnage (par exemple versions majeures pour les changements cassants). Les règles de l'organisation priment.
4. **Plan de migration** : date d'annonce, période de coexistence des versions, communications, retrait ; liste des consommateurs connus et de leur état.
5. **Visualiser** : tableau par itération, graphe en texte (fournisseur → consommateur) ou fichier prêt à coller dans l'outil de planification ; signale les boucles et les chemins critiques.
6. **Suivi à l'ART Sync** : dépendances à risque, retards, nouvelles ; relances (brouillons) aux équipes fournisseurs.
7. **Escalades** : pour une dépendance bloquante sans date confirmée, prépare un message pour le Product Management ou la direction avec options (séquencer autrement, simuler le contrat, versionner).

## Contrôles qualité
Chaque dépendance a un propriétaire, un jalon, une date de confirmation de moins de deux itérations. Les contrats consommés par plusieurs équipes ont une version cible explicite.
