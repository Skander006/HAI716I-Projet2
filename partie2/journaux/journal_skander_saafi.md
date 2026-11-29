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

#### 4.2. Implémentation
J'ai implémenté les règles Simple Majority (SM) et Highest Cumulative Reward (HCR) dans le fichier rules.py, en respectant l'interface commune. SM exploite les couleurs observées chez les partenaires, tandis que HCR exploite les gains cumulés associés à chaque couleur. 
En cas d'égalité, l'agent conserve sa couleur actuelle. Et en cas de mémoire illimitée (très grande), le calcul reste possible.

#### 4.3. Tests et difficultés
J'ai réalisé des tests unitaires avec pytest afin de vérifier le comportement des deux règles, notamment dans les cas limites.
La principale difficulté concernait la gestion de la mémoire illimitée (mem_len = None). J'ai résolu ce problème en exploitant directement le contenu de la mémoire, indépendamment de sa capacité.
Les tests unitaires ont permis de valider les deux implémentations avant leur utilisation dans les simulations.
**Voici une capture d'ecran des tests effectués :**
![capture_tests_regles_de_base.png](capture_tests_regles_de_base.png)
Les 12 tests unitaires (6 par règle) ont tous été validés en 0,07 seconde, couvrant les comportements attendus et les cas limites.

#### 4.4. Résultats expérimentaux
Afin d'étudier le comportement des deux règles implémentées, j'ai réalisé quatre simulations avec une population de 50 agents, une graine aléatoire fixée à 42 et un nombre maximal de 2 000 tours. 
Pour chaque règle, j'ai testé deux configurations : une mémoire illimitée et une mémoire limitée aux 10 dernières interactions.
La population initiale était composée de 32 agents rouges (64 %) et de
18 agents bleus (36 %).

##### Résultats obtenus
| Règle | Mémoire | Consensus | Tours | Gagnant | Gain moyen |
|---|---|---|---:|---|---:|
| SM | Illimitée | Oui | 13 | Rouge | 0,323 |
| HCR | Illimitée | Oui | 13 | Rouge | 0,323 |
| SM | 10 | Oui | 13 | Rouge | 0,329 |
| HCR | 10 | Oui | 13 | Rouge | 0,329 |

##### Analyse et interprétation
Dans les quatre configurations, les agents atteignent un consensus après seulement 13 tours. La couleur rouge, initialement majoritaire dans la population, devient la couleur commune à tous les agents. Ce résultat est cohérent avec notre hypothèse initiale.
J'ai également constaté que les règles SM et HCR produisent des résultats identiques lorsqu'elles utilisent la même longueur de mémoire. Cette observation s'explique par la symétrie des récompenses (+1 en cas d'accord et -1 en cas de désaccord). En effet, la différence entre les gains cumulés des deux couleurs correspond à la différence entre leurs nombres d'observations chez les partenaires. 
Concernant l'influence de la mémoire, sa limitation à 10 observations ne modifie ni le temps de convergence ni la couleur gagnante. Cependant, le gain moyen calculé par le moteur passe de 0,323 à 0,329, soit une augmentation d'environ 1,86 %. Cette différence doit être interprétée avec prudence, notamment en vérifiant la méthode de calcul du gain moyen.

##### Limites et perspectives
Ces premiers résultats sont cohérents avec nos hypothèses, mais une seule graine aléatoire ne permet pas de conclure sur la fiabilité générale des règles. Il sera donc nécessaire de multiplier les simulations avec différentes graines et tailles de population afin d'évaluer leur taux de convergence, leur rapidité et l'influence de la répartition initiale des couleurs.

**Voici une capture d'écran des résultats :**
![capture_resultats_premiere_etape.png](capture_resultats_premiere_etape.png)

### 5. Etape 2 - Nouvelles règles

#### 5.1. Hypothèses
Pour cette deuxième étape, j'ai choisi d'implémenter trois nouvelles règles afin d'étudier différentes manières d'adapter le comportement des agents.

- **Probabilistic Imitation (PI) :** en cas de désaccord, l'agent adopte la couleur de son partenaire avec une probabilité de 50 %. Je pense que cette règle permettra une adaptation rapide, mais que son caractère aléatoire pourra provoquer des fluctuations et ralentir la convergence, notamment dans les grandes populations.
- **Weighted Majority (WM) :** cette règle accorde davantage d'importance aux observations récentes qu'aux anciennes. Je suppose qu'elle permettra aux agents de s'adapter plus rapidement aux changements de la population que Simple Majority. Cependant, cette sensibilité aux interactions récentes pourrait également rendre les décisions moins stables.
- **Win Stay Lose Shift (WSLS) :** l'agent conserve sa couleur lorsqu'il obtient un gain positif et change de couleur en cas de perte. Je pense que cette règle risque de ne pas atteindre le consensus. En effet, lorsque deux agents de couleurs différentes changent simultanément de couleur, ils échangent simplement leurs couleurs sans modifier la répartition globale de la population.

Globalement, je m'attends à ce que Weighted Majority présente le meilleur compromis entre rapidité et fiabilité de convergence parmi ces trois nouvelles règles. Probabilistic Imitation pourrait présenter des résultats plus variables selon les graines, tandis que Win Stay Lose Shift pourrait rester bloquée dans un état sans consensus.

#### 5.2. Implémentation
J'ai implémenté trois nouvelles règles dans le fichier `rules.py` :

- **PI :** exploitation de la dernière interaction et imitation probabiliste du partenaire en cas de défaite (p = 0,5).
- **WM :** calcul d'un score pondéré pour chaque couleur, avec un facteur de décroissance de 0,7 favorisant les observations récentes.
- **WSLS :** conservation de la couleur en cas de victoire et adoption de la couleur du partenaire en cas de défaite.

Les trois règles respectent l'interface commune et utilisent uniquement les informations locales disponibles pour chaque agent.

#### 5.3. Tests et difficultés
J'ai réalisé des tests unitaires pour vérifier les comportements attendus des nouvelles règles ainsi que leurs cas limites.
Pour PI, la principale difficulté concernait la reproductibilité des décisions aléatoires. J'ai utilisé différentes graines pour tester l'imitation et la conservation de la couleur après une défaite.
Pour WM, j'ai vérifié que les observations récentes pouvaient l'emporter sur une majorité d'observations anciennes.
Enfin, les tests de WSLS permettent de vérifier le comportement déterministe de la règle en cas de victoire ou de défaite.

