# HAI716I — Projet 2, partie 2
## Sujet B : Le jeu du tee-shirt

**Auteur :** Skander SAAFI  
**Université de Montpellier - M1 IASD**

### 1. Introduction
L'objectif de ce projet est d'étudier l'émergence d'une convention collective dans un système multi-agents sans coordinateur central. Chaque agent dispose uniquement de ses observations locales et utilise une règle de décision pour choisir sa couleur.
Nous cherchons à comparer différentes règles de mise à jour selon leur capacité à atteindre un consensus, leur vitesse de convergence et leur résistance aux modifications de l'environnement.

### 2. Organisation du travail
Nous avons réparti le projet en deux parties indépendantes, reliées par une interface commune définie dans le fichier `INTERFACE.md`.
Mon binôme est responsable du moteur de simulation, de la formation des paires, du calcul des gains ainsi que des modifications liées au voisinage et aux gains asymétriques.
Je suis responsable des règles de décision, de leurs tests, des modifications liées aux agents têtus et à la mémoire, ainsi que de la comparaison expérimentale des différentes règles.
Le développement est organisé sur deux branches Git distinctes : `moteur` et `regles`.

### 3. Protocole expérimental initial
| Paramètre | Valeur |
|---|---|
| Langage | Python |
| Couleurs | Rouge et bleu |
| Initialisation | Aléatoire, équiprobable |
| Gain en cas d'accord | +1 |
| Gain en cas de désaccord | −1 |
| Nombre maximal de tours | 2 000 |
| Nombre de graines pour la comparaison | 100 |
| Mise à jour des couleurs | Synchrone |
| Mémoire de référence SM | Illimitée |
| Mémoire de référence HCR | 10 interactions |

La mise à jour synchrone permet d'éviter que l'ordre d'exécution des agents influence directement leurs décisions. Les graines sont fixées afin de garantir la reproductibilité des expériences.
Les comparaisons porteront notamment sur le taux de convergence, le nombre de tours nécessaires pour atteindre un consensus et la couleur finale. Une comparaison à longueur de mémoire identique sera également réalisée pour isoler l'influence des règles de décision.

### 4. Etape 1 - Le jeu de base
#### 4.1. Hypothèses
Nous supposons que la règle Simple Majority favorise progressivement la couleur majoritaire dans la population. 
La règle Highest Cumulative Reward devrait également favoriser la convergence en privilégiant la couleur ayant apporté le plus de gains. 
En l'absence de préférence initiale, aucune couleur ne devrait être systématiquement avantagée. Et en fait ça me parait logique car on doit avoir une idée sur les préférences initiales sinon on aura pas le résultat attendu.
