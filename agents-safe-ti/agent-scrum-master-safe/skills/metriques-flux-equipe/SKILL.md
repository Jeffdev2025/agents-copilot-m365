---
name: metriques-flux-equipe
description: Lire et présenter les métriques de flux d'une équipe SAFe (Flow Distribution, Flow Velocity, Flow Time, Flow Load, Flow Efficiency, Flow Predictability) à partir d'exports Jira ou Azure DevOps. À utiliser quand l'utilisateur dit « métriques de flux », « vélocité », « temps de cycle », « WIP », « délai », « efficacité du flux », « répartition du travail », « prévisibilité de l'équipe ».
---

# Métriques de flux de l'équipe

## Règles d'or
- **N'invente aucun chiffre.** Calcule seulement à partir d'un export ou d'un fichier fourni, et indique : période, nombre d'éléments, source, date d'extraction. Sans données : demande l'export (colonnes à fournir dans `references/metriques-flux.md`) ou explique comment l'obtenir.
- Les métriques servent à apprendre : jamais pour évaluer ou classer des personnes. Signale les effets pervers (par exemple pousser la vélocité dégrade la qualité).
- Interprète avec prudence : petits échantillons, éléments sans date, changements de processus. Dis ce que la donnée ne permet pas de conclure.

## Les six métriques SAFe (équipe)
- **Flow Distribution** : proportion des éléments par type (features, enablers, défauts, dette). Aide à équilibrer valeur d'affaires et travail de fond.
- **Flow Velocity** : nombre d'éléments terminés par période.
- **Flow Time** : temps écoulé entre l'entrée dans le flux et la mise en production, y compris les attentes.
- **Flow Load** : nombre d'éléments en cours (actifs ou en attente), donc le WIP.
- **Flow Efficiency** : temps de travail actif divisé par le Flow Time total, en pourcentage.
- **Flow Predictability** : écart entre valeur d'affaires planifiée et obtenue (objectifs du PI de l'équipe).

## Étapes
1. **Cadrer** : équipe, période (itérations ou PI), types d'éléments, définition de « terminé » (la DoD).
2. **Vérifier les données** : colonnes de dates (création, début, fin, mise en production), type, statut. Liste les anomalies (dates absentes, éléments rouverts).
3. **Calculer** avec l'interpréteur de code (pandas) si un fichier est fourni, en montrant la méthode ; sinon décrire le calcul à faire. Conserve les valeurs brutes dans un tableau.
4. **Présenter** selon `references/metriques-flux.md` : valeur, période, échantillon, lecture prudente, question pour l'équipe.
5. **Pistes** : 1 à 3 hypothèses à tester (par exemple limiter le WIP, réduire l'attente de revue de contrat), jamais des ordres.
6. **Pour la rétro et le Coach Sync** : résume en 5 puces ; marque « À valider ».

## Spécificités API
Distingue les éléments par type : nouvelle API ou version, changement non rétrocompatible, correctif, enabler (outillage, pipeline, sécurité), dette. Suis le délai de revue de contrat et de publication de documentation si les données existent.
