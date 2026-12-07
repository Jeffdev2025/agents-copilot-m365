# Modèle de Definition of Done pour une API (à adapter par l'équipe)

| Niveau | Critère | Preuve attendue | Automatisé ? |
|---|---|---|---|
| Story | Code revu par un pair, fusionné dans la branche principale | Pull request approuvée | |
| Story | Tests unitaires et d'intégration réussis | Rapport du pipeline | |
| Story | Contrat OpenAPI mis à jour et valide (lint sans erreur) | Rapport du linter | |
| Story | Exemples de requêtes et réponses ajoutés au contrat | Contrat | |
| Story | Codes d'erreur et corps d'erreur documentés (format de problème standard, p. ex. RFC 9457) | Contrat | |
| Story | Tests de contrat côté fournisseur passent ; consommateurs connus avertis si changement | Rapport de tests | |
| Story | Aucun changement non rétrocompatible sans nouvelle version majeure et plan de dépréciation | Rapport de comparaison de contrats | |
| Story | Sécurité : authentification et autorisation vérifiées, validation des entrées, aucun secret dans le dépôt, analyse de dépendances sans vulnérabilité critique | Rapports d'analyse | |
| Story | Journalisation, identifiant de corrélation, métriques et alertes configurés | Tableau de bord | |
| Story | Documentation du développeur à jour (guide, exemples, limites) | Lien de publication | |
| Feature | Démonstrable dans un environnement proche de la production (System Demo) | Démo | |
| Feature | Test de performance de base ; limites de débit documentées | Rapport | |
| Livraison | Déploiement automatisé, retour arrière testé, notes de version publiées | Journal de déploiement | |

## Version courte pour la salle
1. Revu, testé, fusionné. 2. Contrat OpenAPI à jour. 3. Erreurs et exemples documentés. 4. Tests de contrat OK. 5. Sécurité vérifiée. 6. Observabilité en place. 7. Documentation publiée. 8. Aucun changement cassant sans annonce.

## Brouillon d'annonce
Objet : Mise à jour de la DoD – équipe [nom]
Bonjour à tous, suite à la rétrospective du [date], nous ajoutons : [critère]. Entrée en vigueur : itération [n]. (Brouillon, à valider par l'équipe.)
