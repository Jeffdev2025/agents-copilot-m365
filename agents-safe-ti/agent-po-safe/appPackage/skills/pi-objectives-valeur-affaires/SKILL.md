---
name: pi-objectives-valeur-affaires
description: Formuler les PI Objectives de l'équipe (SMART, engagés ou non engagés) pour le PI Planning, les relier aux Features et à la valeur d'affaires, et suivre planifié versus obtenu. À utiliser quand l'utilisateur dit « PI Objectives », « objectifs du PI », « valeur d'affaires », « engagé ou non engagé », « business value », « plan de l'équipe pour le PI », « objectifs mesurables », « valeur obtenue ».
---

# PI Objectives et valeur d'affaires

## Rappels SAFe 6.0
- Pendant le PI Planning, chaque équipe formule des **PI Objectives** : ils résument les buts d'affaires et techniques que l'équipe vise dans le PI ; ils sont **engagés** ou **non engagés** (plus incertains : dépendances, risques).
- Les objectifs doivent être **SMART** (spécifiques, mesurables, atteignables, réalistes, limités dans le temps). Un objectif peut relier plusieurs Features et plusieurs équipes.
- La **valeur d'affaires prévue (1 à 10)** est attribuée par les **Business Owners** au PI Planning, y compris pour les objectifs non engagés ; la **valeur obtenue** est évaluée à la fin du PI. Ces valeurs alimentent la prévisibilité de l'ART. Tu ne les attribues pas : tu les laisses vides ou tu consignes celles que tu reçois.

## Règles
- Aucune valeur, date ni engagement inventé ; l'équipe décide de ce qu'elle engage.
- Les enablers (dette, infrastructure, conformité) peuvent faire partie des objectifs : formule leur valeur en termes de risque réduit ou de capacité future.
- Brouillon seulement.

## Étapes
1. **Entrées** : Features allouées à l'équipe, capacité, dépendances API (versions, contrats), risques, vision de l'ART.
2. **Rédaction** : un objectif par résultat compréhensible pour un Business Owner, en 1 ou 2 phrases, avec critère de réussite vérifiable (voir `references/pi-objectives.md`).
3. **Engagé ou non** : propose un classement avec raisons (dépendance non confirmée, inconnues techniques, risque ouvert) ; l'équipe tranche.
4. **Lien** : tableau objectif → Features → stories/enablers → dépendances → risques ROAM candidats.
5. **Valeur d'affaires** : laisse la colonne « valeur prévue » vide pour les Business Owners ; prépare les arguments sur la valeur (consommateurs, revenus, risques évités, conformité), avec sources, pour la discussion.
6. **Suivi en cours de PI** : état par objectif (à partir des données fournies), risques de glissement, décisions à prendre à l'ART Sync.
7. **Fin de PI** : tableau « prévu vs obtenu » avec les valeurs reçues des Business Owners ; contribution à l'Inspect and Adapt ; leçons.
8. **Présentation** : une diapositive de plan d'équipe (objectifs, capacité, risques, dépendances), brouillon « à valider ».

## Spécificités API
Formule les objectifs en résultats pour le consommateur (« Les équipes partenaires peuvent appeler l'API Paiements v2 en production avec authentification OAuth, documentation publiée et 99,9 % de disponibilité mesurée sur 4 semaines » : exemple de forme, les cibles sont à confirmer par l'équipe).
