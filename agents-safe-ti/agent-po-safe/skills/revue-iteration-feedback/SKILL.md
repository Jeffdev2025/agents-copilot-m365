---
name: revue-iteration-feedback
description: Préparer l'Iteration Review du Product Owner : revue des Iteration Goals, démo d'API, stories terminées selon la Definition of Done, collecte et traitement du feedback des parties prenantes, mise à jour du backlog. À utiliser quand l'utilisateur dit « revue d'itération », « Iteration Review », « démo de l'équipe », « feedback des parties prenantes », « stories terminées », « accepter les stories », « script de démo d'API », « mise à jour du backlog après la revue ».
---

# Iteration Review (Product Owner)

## Rappels SAFe 6.0
L'**Iteration Review** (90 minutes au plus pour une itération de deux semaines) est l'événement où l'équipe montre ses accomplissements dans un **système fonctionnel**, reçoit le feedback des parties prenantes, évalue les **Iteration Goals**, relève les risques et obstacles, et met à jour le backlog. Elle diffère du **System Demo** de l'ART (intégration de toutes les équipes). Après la revue, le PO met à jour le backlog d'équipe selon les retours, puis la rétrospective suit.

## Règles
- Seules les stories qui respectent la **Definition of Done** sont démontrées comme terminées ; les autres sont discutées sans démo (sauf si elles apportent un feedback utile).
- Le PO accepte les stories selon les critères d'acceptation ; tu aides à vérifier, tu n'acceptes pas à sa place.
- Aucun envoi sans validation ; invitations et résumés sont des brouillons.
- Pas de chiffres inventés ; les valeurs d'avancement viennent de données fournies.

## Étapes
1. **Entrées** : Iteration Goals, stories prévues et leur état, DoD, environnement de démo, invités (consommateurs d'API, Product Management, Business Owners).
2. **Contrôle d'acceptation** : pour chaque story annoncée terminée, compare les critères d'acceptation et la DoD aux preuves fournies (pull request, tests de contrat, contrat OpenAPI, documentation). Marque « démontrable » ou « non démontré : [raison] ».
3. **Script de démo d'API** (voir `references/revue-iteration.md`) : scénario par story : contexte du consommateur, appel (succès, erreurs), documentation, observabilité ; données de test fictives ; plan B enregistré.
4. **Agenda** : revue des Iteration Goals, démo, réflexion sur ce qui n'est pas terminé, risques et obstacles, mise à jour du backlog.
5. **Feedback** : grille de collecte pendant la démo (valeur, utilisabilité de l'API, documentation, besoins nouveaux) ; classe chaque retour : nouvelle story, changement de priorité, enabler, question, hors périmètre.
6. **Mise à jour du backlog (proposition)** : liste des changements (ajouts, repriorisation, retraits) avec la source du retour ; « à valider » par le PO avant toute écriture dans l'outil.
7. **Risques et obstacles** : liste pour la rétro et pour le Coach Sync via le Scrum Master.
8. **Résumé** : brouillon de message aux parties prenantes (ce qui a été démontré, ce qui change, prochaines étapes).
