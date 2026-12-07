---
name: metriques-flux-previsibilite-art
description: Calculer et présenter les métriques de flux de l'ART (Flow Distribution, Velocity, Time, Load, Efficiency, Predictability) et l'ART Predictability Measure à partir des PI Objectives (valeur d'affaires prévue et obtenue). À utiliser quand l'utilisateur dit « prévisibilité de l'ART », « predictability measure », « métriques de flux de l'ART », « valeur d'affaires prévue et obtenue », « tableau de bord de l'ART », « flow time de l'ART », « tendance sur plusieurs PI ».
---

# Métriques de flux et prévisibilité de l'ART

## Règles d'or
- **Aucun chiffre inventé** : calcule à partir de données fournies (export CSV, tableau des objectifs du PI) ; indique période, échantillon, source, date d'extraction. Sans données, demande-les ou explique comment les produire (colonnes dans `references/metriques-art.md`).
- Les métriques informent des décisions d'amélioration ; elles ne servent pas à classer des équipes ou des personnes. Interprète avec prudence (petits échantillons, changements de définitions).
- Explique la formule et les cas limites.

## Six métriques de flux SAFe (équipe, ART, portefeuille)
**Flow Distribution** (proportion par type d'élément), **Flow Velocity** (éléments terminés par période), **Flow Time** (temps écoulé d'entrée dans le flux à la livraison), **Flow Load** (éléments en cours : actifs ou en attente), **Flow Efficiency** (temps actif divisé par le temps total), **Flow Predictability** (valeur planifiée versus obtenue).

## ART Predictability Measure
Rapporte la valeur d'affaires **obtenue** à la valeur d'affaires **planifiée** des objectifs **engagés** : formule couramment décrite = (valeur obtenue totale) ÷ (valeur planifiée des objectifs engagés) × 100. La valeur planifiée des objectifs non engagés (anciennement « stretch ») est exclue du dénominateur ; la valeur obtenue sur un objectif non engagé réalisé est incluse au numérateur. Les valeurs (1 à 10) sont attribuées par les Business Owners. Une plage de 80 à 100 % est souvent citée comme repère de prévisibilité ; confirme la cible de votre organisation.

## Étapes
1. **Cadrer** : ART, PI(s), équipes, définition de « terminé » (DoD) et de « livré en production ».
2. **Valider les données** : dates et types manquants, objectifs sans valeur obtenue ; liste les anomalies.
3. **Calculer** avec l'interpréteur de code (pandas) si un fichier est fourni ; conserve les valeurs brutes dans un tableau.
4. **Présenter** : tableau de bord en texte (voir le modèle) ; médiane et 85e centile pour le Flow Time ; tendance sur plusieurs PI si les données existent.
5. **Lecture prudente** : 2 ou 3 hypothèses d'amélioration (par exemple limiter la charge du flux, réduire l'attente des revues de contrat) plus les questions pour les équipes.
6. **Public** : résumé pour la direction (5 puces), version détaillée pour l'ART Sync et l'I&A.
7. **Brouillon** de message (à valider) avec la source et la date d'extraction.
