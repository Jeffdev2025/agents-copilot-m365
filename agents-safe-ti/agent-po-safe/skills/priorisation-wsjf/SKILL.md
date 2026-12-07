---
name: priorisation-wsjf
description: Prioriser des Features, enablers ou stories avec WSJF (Weighted Shortest Job First) : coût du délai (valeur utilisateur ou affaires, criticité dans le temps, réduction du risque ou opportunité) divisé par la taille de la tâche, en estimation relative. À utiliser quand l'utilisateur dit « WSJF », « prioriser », « coût du délai », « séquencer le backlog », « quoi faire en premier », « cost of delay », « classement des Features ».
---

# Priorisation WSJF

## Principe SAFe
**WSJF = Coût du délai ÷ taille de la tâche.** Le **coût du délai** est la somme de trois composantes relatives : **valeur pour l'utilisateur ou l'affaire**, **criticité dans le temps**, **réduction du risque et/ou création d'opportunité** (ex. un enabler). Les composantes et la taille s'estiment **relativement** (échelle de type Fibonacci) en groupe : l'élément le plus petit de chaque colonne reçoit la plus petite valeur. WSJF ignore les coûts irrécupérables et sert à **séquencer**, pas à calculer un rendement.

## Règles
- **N'invente aucun score.** Les scores viennent des participants (PO, Product Management, architecte, équipe) ; si absents, fournis une grille vide ou une proposition marquée « hypothèse à confirmer en atelier ».
- Mets en garde contre les biais (valeurs gonflées, effet de la voix la plus forte, taille mal estimée).
- Les résultats sont un point de départ de la discussion : le PO et Product Management tranchent ; les Business Owners valident les priorités de l'ART.

## Étapes
1. **Liste des éléments** : Features, enablers, stories candidates (avec identifiants). Regroupe uniquement des éléments comparables.
2. **Atelier** : rappelle l'échelle relative (1, 2, 3, 5, 8, 13, 20) et l'ordre : choisir l'élément de référence de chaque colonne, puis comparer. Utilise `references/grille-wsjf.md`.
3. **Calcul** : coût du délai = valeur + criticité + risque/opportunité ; WSJF = coût du délai ÷ taille. Avec l'interpréteur de code si un fichier est fourni ; montre la formule et les valeurs brutes.
4. **Contrôles** : élément à score élevé mais de grande taille ou à forte dépendance ; élément à criticité temporelle liée à une date réelle (source requise) ; enablers sous-estimés.
5. **Séquencement** : ordre WSJF, ajusté aux dépendances techniques (un contrat doit précéder ses consommateurs) ; indique les écarts avec le WSJF pur et pourquoi.
6. **Sensibilité** : refais le classement en changeant un score ou une taille douteuse ; montre ce qui bouge.
7. **Communication** : brouillon de note à Product Management et à l'équipe, « à valider ».

## Spécificités API
La réduction du risque inclut : retrait d'une version non supportée, faille de sécurité, dette qui bloque l'adoption ; l'opportunité inclut : nouveau consommateur stratégique, ouverture à des partenaires.
