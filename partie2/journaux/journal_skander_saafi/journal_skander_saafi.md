# HAI716I — Projet 2, partie 2
## Sujet B : Le jeu du tee-shirt

**Auteur :** Skander SAAFI  
**Université de Montpellier - M1 IASD**

### 1. Introduction
L'objectif de ce projet est d'étudier l'émergence d'une convention collective dans un système multi-agents sans coordinateur central. Chaque agent dispose uniquement de ses observations locales et utilise une règle de décision pour choisir sa couleur.
Nous cherchons à comparer différentes règles de mise à jour selon leur capacité à atteindre un consensus, leur vitesse de convergence et leur résistance aux modifications de l'environnement.

### 2. Organisation du travail
Nous avons initialement réparti le projet en deux parties indépendantes, reliées par une interface commune définie dans le fichier `INTERFACE.md`.
Mon binôme était principalement responsable du moteur de simulation, de la formation des paires et du calcul des gains. J'étais principalement responsable des règles de décision, de leurs tests et des expérimentations comparatives.
Au cours du développement, cette répartition a évolué. J'ai également pris en charge les quatre modifications expérimentales : les agents têtus, la mémoire, le voisinage et les gains asymétriques, ainsi que les tests associés, l'analyse des résultats et la génération des graphiques.
Le développement a été organisé sur deux branches Git distinctes, `moteur` et `regles`, progressivement fusionnées dans la branche `main`.

#### 2.1. Chronologie du développement
Le développement a été réalisé progressivement, avec des commits réguliers permettant de conserver une trace des implémentations, des tests, des hypothèses et des expérimentations.
Les hypothèses relatives aux quatre modifications ont été rédigées avant le lancement des expériences correspondantes. L'historique Git permet de retrouver les différentes étapes de cette démarche.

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
Je suppose que la règle Simple Majority favorise progressivement la couleur majoritaire dans la population.
La règle Highest Cumulative Reward devrait également favoriser la convergence en privilégiant la couleur ayant apporté le plus de gains.
En l'absence de préférences individuelles et avec des gains symétriques, aucune couleur ne devrait être systématiquement avantagée. La répartition initiale des couleurs et les interactions aléatoires pourraient cependant influencer la couleur du consensus final.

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

##### Reproduction des résultats
Les quatre simulations peuvent être reproduites depuis le dossier `partie2` avec les commandes suivantes :

```bash
python engine.py --rule simple_majority --n 50 --seed 42 --max-rounds 2000
python engine.py --rule cumulative_reward --n 50 --seed 42 --max-rounds 2000
python engine.py --rule simple_majority --n 50 --seed 42 --max-rounds 2000 --mem-len 10
python engine.py --rule cumulative_reward --n 50 --seed 42 --max-rounds 2000 --mem-len 10
```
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

##### Origine et inspiration des règles

| Règle | Origine ou inspiration |
|---|---|
| SM | Règle majoritaire présentée dans le cours 5 sur la communication et la coopération entre agents. |
| HCR | Règle de la plus forte récompense cumulée présentée dans le cours 5. |
| PI | Adaptation du principe d'imitation probabiliste issu de l'apprentissage social. |
| WM | Adaptation de Simple Majority avec une pondération exponentielle des observations favorisant les plus récentes. |
| WSLS | Stratégie Win-Stay Lose-Shift issue de la théorie des jeux, adaptée au jeu du tee-shirt. |

Les trois nouvelles règles permettent d'étudier respectivement l'influence du hasard, de l'ancienneté des observations et de la dernière récompense sur la coordination collective.
#### 5.3. Tests et difficultés
J'ai réalisé des tests unitaires pour vérifier les comportements attendus des nouvelles règles ainsi que leurs cas limites.
Pour PI, la principale difficulté concernait la reproductibilité des décisions aléatoires. J'ai utilisé différentes graines pour tester l'imitation et la conservation de la couleur après une défaite.
Pour WM, j'ai vérifié que les observations récentes pouvaient l'emporter sur une majorité d'observations anciennes.
Enfin, les tests de WSLS permettent de vérifier le comportement déterministe de la règle en cas de victoire ou de défaite.

#### 5.4 Expérimentations et comparaison des règles

##### 5.4.1 Protocole expérimental
Afin d'évaluer les performances des nouvelles règles et de les comparer aux règles étudiées en cours, j'ai développé le script`exp_regles.py`, permettant d'automatiser les simulations et d'enregistrer leurs résultats dans un fichier CSV.
Les paramètres expérimentaux retenus sont les suivants :

| Paramètre | Valeur |
|---|---|
| Nombre de règles | 5 |
| Tailles de population | 10, 50, 100, 200, 500 |
| Nombre de graines par configuration | 100 |
| Graines | 0 à 99 |
| Nombre maximal de tours | 2 000 |
| Taille de mémoire | 10 |
| Gain en cas d'accord | +1 |
| Gain en cas de désaccord | -1 |
| Probabilité d'imitation (PI) | 0,5 |
| Facteur de décroissance (WM) | 0,7 |

J'ai choisi une taille de mémoire identique pour toutes les règles afin de limiter les différences de comportement liées à ce paramètre et de rendre la comparaison plus équitable.
Avant de lancer l'expérience complète, j'ai effectué un premier test sur 30 simulations, avec des populations de 10 et 50 agents et trois graines différentes. Cette étape m'a permis de vérifier le bon fonctionnement du script et l'enregistrement des résultats.
L'expérience complète représente 2 500 simulations, exécutées en 324,07 secondes.
Les résultats sont disponibles dans :`results/regles/comparison.csv`.
Commande utilisée : `python exp_regles.py --experiment comparison`

![capture_terminal_simulation_regles.png](capture_terminal_simulation_regles.png)
![capture_simulation_regles.png](capture_simulation_regles.png)

##### 5.4.2 Taux de convergence
Le premier critère étudié est la capacité de chaque règle à atteindre un consensus avant la limite de 2 000 tours.

| Règle | Consensus atteints | Échecs | Taux de convergence |
|---|---:|---:|---:|
| SM | 500 | 0 | 100 % |
| HCR | 500 | 0 | 100 % |
| PI | 482 | 18 | 96,4 % |
| WM | 500 | 0 | 100 % |
| WSLS | 0 | 500 | 0 % |

![Taux de convergence](../../figures/regles/comparison_convergence.png)

Les règles SM, HCR et WM atteignent systématiquement un consensus dans les configurations étudiées.
PI présente également un taux de convergence élevé. Cependant, les 18 échecs observés concernent exclusivement les populations de 500 agents, ce qui montre une difficulté de passage à l'échelle.
Enfin, WSLS n'atteint aucun consensus malgré les 2 000 tours autorisés pour chaque simulation.

##### 5.4.3 Vitesse de convergence
Le deuxième critère étudié est le nombre moyen de tours nécessaires pour atteindre un consensus.

| Population | SM | HCR | PI | WM |
|---|---:|---:|---:|---:|
| 10 | 10,07 | 10,07 | 19,53 | 8,58 |
| 50 | 18,60 | 18,60 | 145,99 | 14,07 |
| 100 | 22,69 | 22,69 | 259,83 | 16,36 |
| 200 | 24,90 | 24,90 | 528,77 | 18,40 |
| 500 | 27,90 | 27,90 | 969,60 | 20,98 |

![Temps de convergence](../../figures/regles/comparison_rounds.png)

Ces moyennes sont calculées uniquement sur les simulations ayant atteint un consensus. WSLS est donc exclue de ce tableau.
On observe que l'augmentation de la taille de la population entraîne une augmentation du nombre moyen de tours pour toutes les règles capables de converger.
Cependant, cette augmentation est beaucoup plus importante pour PI que pour les règles majoritaires.
Pour une population de 500 agents, PI nécessite en moyenne 969,60 tours parmi les simulations réussies, contre seulement 20,98 tours pour WM.
WM apparaît ainsi comme la règle la plus rapide dans toutes les configurations étudiées.

##### 5.4.4 Étude des couleurs gagnantes
J'ai également étudié la répartition des couleurs gagnantes afin de détecter une éventuelle préférence pour une couleur.

| Règle | Victoires rouges | Victoires bleues | Échecs |
|---|---:|---:|---:|
| SM | 265 | 235 | 0 |
| HCR | 265 | 235 | 0 |
| PI | 245 | 237 | 18 |
| WM | 254 | 246 | 0 |
| WSLS | 0 | 0 | 500 |

Les résultats ne montrent pas de préférence marquée pour une couleur particulière.
Cette observation est cohérente avec la symétrie des gains et l'initialisation aléatoire des couleurs. Elle ne suffit cependant pas à démontrer statistiquement l'absence de biais.

##### 5.4.5 Confrontation aux hypothèses initiales
| Règle | Hypothèse initiale | Observation | Bilan |
|---|---|---|---|
| PI | Ralentissement pour les grandes populations | Temps de convergence élevé et 18 échecs | Confirmée |
| WM | Convergence plus rapide | Meilleure vitesse pour toutes les populations | Confirmée |
| WM | Risque d'une régularité moindre | Écarts-types inférieurs à SM/HCR | Non confirmée |
| WSLS | Difficulté ou impossibilité de convergence | Aucun consensus atteint | Confirmée |

Les expérimentations confirment la majorité de mes hypothèses.
Le résultat le plus intéressant concerne WM, qui améliore simultanément la vitesse et la régularité de convergence, sans diminution du taux de réussite observé.

##### Dispersion des temps de convergence

| Population | SM | HCR | PI | WM |
|---|---:|---:|---:|---:|
| 10 | 6,79 | 6,79 | 15,12 | 4,27 |
| 50 | 7,27 | 7,27 | 137,76 | 4,14 |
| 100 | 7,28 | 7,28 | 179,12 | 4,87 |
| 200 | 6,99 | 6,99 | 351,03 | 4,49 |
| 500 | 7,02 | 7,02 | 474,79 | 4,75 |

Les écarts-types sont calculés uniquement sur les simulations ayant atteint un consensus.
WM présente les écarts-types les plus faibles pour toutes les tailles de population étudiées. Elle offre donc une convergence non seulement plus rapide, mais également plus régulière.
À l'inverse, PI présente une dispersion importante, qui augmente avec la taille de la population.

### 6. Modification de l'environnement

#### 6.1 Introduction des agents têtus

##### 6.1.1 Hypothèses
Dans cette expérience, une fraction de la population est constituée d'agents têtus, qui conservent systématiquement la couleur bleue, indépendamment de leurs interactions.
Je suppose que :
- L'augmentation de la proportion d'agents têtus favorisera la convergence vers la couleur bleue.
- Une faible proportion d'agents têtus pourrait suffire à influencer le comportement de toute la population.
- SM et HCR pourraient rencontrer des difficultés lorsque la majorité des agents ordinaires favorise initialement la couleur rouge.
- WM devrait s'adapter plus rapidement à l'influence des agents têtus grâce à la pondération des observations récentes.
- PI devrait progressivement favoriser la couleur bleue, mais nécessiter davantage de tours.
- WSLS pourrait désormais atteindre un consensus, car la présence d'agents têtus rompt l'invariant précédemment observé sur le nombre d'agents de chaque couleur.

L'objectif est de vérifier ces hypothèses et d'évaluer l'influence de la proportion d'agents têtus sur les performances des différentes règles.

###### 6.1.2 Implémentation et protocole expérimental
En collaboration avec mon binôme, le moteur a été adapté afin de permettre l'introduction d'agents têtus.
Ces agents sont sélectionnés aléatoirement lors de l'initialisation de la population et leur couleur est fixée au bleu. Ils participent normalement aux interactions, mais ne peuvent jamais modifier leur couleur.
J'ai ensuite développé la fonction `run_stubborn_experiment()` dans `exp_regles.py` afin d'automatiser les expérimentations.

| Paramètre | Valeur |
|---|---|
| Population | 100 agents |
| Proportion d'agents têtus | 0, 1, 2, 5, 10, 15, 20 % |
| Couleur des agents têtus | Bleu |
| Taille de mémoire | 10 |
| Graines | 0 à 99 |
| Nombre maximal de tours | 2 000 |
| Règles étudiées | SM, HCR, PI, WM, WSLS |
| Nombre de simulations | 3 500 |

La population et la taille de mémoire sont maintenues constantes afin d'isoler l'influence de la proportion d'agents têtus.

##### 6.1.3 Tests et difficultés rencontrées
Un test préliminaire de 105 simulations a été effectué avec succès en 1,85 seconde.
L'expérience complète de 3500 simulations a été exécutée en 159,06 secondes.
Commande utilisée : `python exp_regles.py --experiment stubborn`
Les résultats sont enregistrés dans : `results/regles/stubborn.csv`.

![capture_terminal_simulation_stubborn.png](capture_terminal_simulation_stubborn.png)
![capture_simulation_stubborn.png](capture_simulation_stubborn.png)

##### 6.1.4 Résultats expérimentaux
Le premier indicateur étudié est la probabilité d'atteindre un consensus bleu avant la limite de 2 000 tours.

| Agents têtus | SM | HCR | PI | WM | WSLS |
|---|---:|---:|---:|---:|---:|
| 0 % | 41 % | 41 % | 38 % | 46 % | 0 % |
| 1 % | 59 % | 59 % | 100 % | 60 % | 100 % |
| 2 % | 65 % | 65 % | 100 % | 75 % | 100 % |
| 5 % | 85 % | 85 % | 100 % | 96 % | 100 % |
| 10 % | 99 % | 99 % | 100 % | 100 % | 100 % |
| 15 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| 20 % | 100 % | 100 % | 100 % | 100 % | 100 % |

![Consensus bleu](../../figures/modifications/stubborn_blue_win.png)

Comme prévu, aucun consensus rouge n'a été observé en présence d'agents têtus bleus.
Cependant, empêcher un consensus rouge ne garantit pas nécessairement l'apparition d'un consensus bleu.
Le deuxième indicateur étudié est le nombre moyen de tours nécessaires pour atteindre un consensus.

| Agents têtus | SM/HCR | PI | WM | WSLS |
|---|---:|---:|---:|---:|
| 0 % | 22,69 | 259,83 | 16,36 | - |
| 1 % | 21,90 | 259,94 | 16,85 | 442,06 |
| 2 % | 20,52 | 158,65 | 15,21 | 220,90 |
| 5 % | 18,39 | 93,81 | 13,47 | 89,83 |
| 10 % | 14,36 | 55,33 | 9,91 | 40,50 |
| 15 % | 12,03 | 36,08 | 8,47 | 27,74 |
| 20 % | 10,73 | 30,00 | 7,59 | 19,08 |

Les moyennes sont calculées uniquement sur les simulations ayant atteint un consensus.

![Temps de convergence](../../figures/modifications/stubborn_rounds.png)
##### 6.1.5 Analyse et interprétation
**Simple Majority et Highest Cumulative Reward**
Les deux règles produisent de nouveau des résultats strictement identiques.
Leur probabilité de consensus bleu augmente progressivement avec la proportion d'agents têtus.
Cependant, pour une proportion de 1 %, seules 59 % des simulations atteignent un consensus.

L'analyse des simulations échouées montre que les agents ordinaires finissent tous par adopter la couleur rouge, tandis que les agents têtus conservent leur couleur bleue.
Les agents ordinaires continuent à observer une majorité rouge, ce qui peut maintenir la population dans une configuration de quasi-consensus.
À partir de 15 % d'agents têtus, toutes les simulations étudiées atteignent un consensus bleu.

**Weighted Majority**
WM présente une meilleure capacité à atteindre un consensus bleu que SM et HCR pour les faibles proportions d'agents têtus.
Avec 5 % d'agents têtus, WM atteint un consensus bleu dans 96 % des simulations, contre 85 % pour SM et HCR.
À partir de 10 %, WM atteint un consensus bleu dans toutes les simulations étudiées. Elle conserve également les meilleurs temps moyens de convergence. Avec 20 % d'agents têtus, seulement 7,59 tours sont nécessaires en moyenne.

**Probabilistic Imitation**
Contrairement aux règles majoritaires, PI atteint un consensus bleu dans toutes les simulations dès l'introduction d'un seul agent têtu.
L'absence de dépendance à une majorité historique permet aux agents rouges d'adopter la couleur bleue même lorsque celle-ci est minoritaire.
L'agent têtu constitue une source permanente d'influence en faveur du bleu.
Cependant, la convergence reste relativement lente pour les faibles proportions d'agents têtus.
Le temps moyen passe de 259,94 tours avec 1 % d'agents têtus à 30 tours avec 20 %.

**Win Stay Lose Shift**
Cette règle présente le changement de comportement le plus important. Sans agents têtus, aucune simulation ne convergeait. Avec un seul agent têtu, toutes les simulations atteignent désormais un consensus bleu.
Ce résultat s'explique par la rupture de l'invariant sur le nombre d'agents rouges. Lorsqu'un agent rouge rencontre un agent bleu ordinaire, les deux agents échangent leurs couleurs.
En revanche, lorsqu'un agent rouge rencontre un agent bleu têtu, seul l'agent rouge change de couleur. Le nombre d'agents rouges diminue alors d'une unité.
Dans les conditions étudiées : $$N_R(t+1) \leq N_R(t)$$
Le nombre d'agents rouges ne peut donc plus augmenter.
L'augmentation de la proportion d'agents têtus accélère ce mécanisme : le temps moyen de convergence passe de 442,06 tours avec 1 % d'agents têtus à 19,08 tours avec 20 %.

##### 6.1.6 Confrontation aux hypothèses

| Hypothèse | Bilan |
|---|---|
| Les agents têtus favorisent le bleu | Confirmée |
| Une faible minorité peut influencer toute la population | Confirmée |
| SM et HCR peuvent rencontrer des blocages | Confirmée |
| WM s'adapte plus rapidement | Confirmée |
| PI favorise progressivement le bleu mais reste lente | Confirmée |
| WSLS devient capable de converger | Confirmée |

L'ensemble des hypothèses initiales est globalement confirmé par les résultats expérimentaux.
Le résultat le plus surprenant est la capacité de PI et WSLS à atteindre systématiquement un consensus bleu dans les simulations réalisées avec un seul agent têtu.

#### 6.2. Modification de la mémoire

##### 6.2.1 Hypothèses
Je suppose qu'une mémoire courte favorise une adaptation rapide, mais peut rendre les décisions moins stables.
À l'inverse, une mémoire longue pourrait stabiliser les comportements tout en ralentissant la convergence.
Je m'attends à ce que SM et HCR soient davantage influencées par la taille de mémoire que WM, puisque cette dernière privilégie les observations récentes.
Avec une mémoire de taille 1, SM, HCR et WM devraient se comporter comme WSLS. PI et WSLS devraient rester insensibles à cette modification, car elles utilisent uniquement la dernière interaction.
L'objectif est de déterminer si une taille de mémoire intermédiaire offre un meilleur compromis entre rapidité et fiabilité de convergence.

#### 6.2.2 Implémentation et protocole expérimental
J'ai développé la fonction `run_memory_experiment()` dans `exp_regles.py` afin d'étudier l'influence de la capacité de mémoire sur les cinq règles de décision.
Le paramètre `mem_len` permet de limiter le nombre d'observations conservées par chaque agent. La valeur `None` correspond à une mémoire illimitée.

| Paramètre | Valeur |
|---|---|
| Population | 100 agents |
| Tailles de mémoire | 1, 2, 5, 10, 20, 50, illimitée |
| Graines | 0 à 99 |
| Maximum de tours | 2 000 |
| Règles | SM, HCR, PI, WM, WSLS |
| Nombre de simulations | 3 500 |

Les autres paramètres restent constants afin d'isoler l'influence de la taille de mémoire.

#### 6.2.3 Exécution
L'expérience complète de 3500 simulations a été exécutée avec succès en 279,91 secondes.
Commande utilisée : `python exp_regles.py --experiment memory`
Les résultats sont enregistrés dans `results/modifications/memory.csv`.
Voici une capture d'ecrans de quelques résultats sur le fichier `results/modifications/memory.csv` :
![capture_resultats_simulation_memory.png](capture_resultats_simulation_memory.png)

#### 6.2.4 Résultats expérimentaux

**Taux de convergence**

| Mémoire | SM | HCR | PI | WM | WSLS |
|---|---:|---:|---:|---:|---:|
| 1 | 0 % | 0 % | 100 % | 0 % | 0 % |
| 2 | 100 % | 100 % | 100 % | 0 % | 0 % |
| 5 | 100 % | 100 % | 100 % | 100 % | 0 % |
| 10 | 100 % | 100 % | 100 % | 100 % | 0 % |
| 20 | 100 % | 100 % | 100 % | 100 % | 0 % |
| 50 | 100 % | 100 % | 100 % | 100 % | 0 % |
| Illimitée | 100 % | 100 % | 100 % | 100 % | 0 % |

![Taux de convergence](../../figures/modifications/memory_convergence.png)

**Nombre moyen de tours avant consensus**

| Mémoire | SM/HCR | PI | WM | WSLS |
|---|---:|---:|---:|---:|
| 1 | - | 259,83 | - | - |
| 2 | 19,40 | 259,83 | - | - |
| 5 | 18,50 | 259,83 | 16,97 | - |
| 10 | 22,69 | 259,83 | 16,36 | - |
| 20 | 24,67 | 259,83 | 16,49 | - |
| 50 | 25,98 | 259,83 | 16,49 | - |
| Illimitée | 26,06 | 259,83 | 16,49 | - |

![Temps de convergence](../../figures/modifications/memory_rounds.png)
Les moyennes sont calculées uniquement sur les simulations ayant atteint un consensus.

#### 6.2.5 Analyse et interprétation
**Simple Majority et Highest Cumulative Reward**
Les deux règles produisent des résultats identiques pour toutes les tailles de mémoire étudiées.
Avec une mémoire de taille 1, elles reproduisent le comportement de WSLS : les agents copient la couleur de leur partenaire sans modifier la proportion globale des couleurs.
À partir d'une mémoire de taille 2, toutes les simulations atteignent un consensus. La meilleure performance est obtenue avec une mémoire de taille 5, avec 18,50 tours en moyenne.
Au-delà, le temps de convergence augmente progressivement jusqu'à 26,06 tours avec une mémoire illimitée. Cela peut s'expliquer par la conservation d'observations anciennes qui ralentissent l'adaptation des agents.

**Weighted Majority**
WM présente un résultat inattendu : aucune simulation ne converge avec une mémoire de taille 2.
En effet, l'observation récente possède un poids de 1, contre 0,7 pour l'observation précédente. La dernière observation l'emporte donc systématiquement, ce qui reproduit le comportement de WSLS.
Pour les tailles testées à partir de 5, toutes les simulations convergent. La meilleure performance est obtenue avec une mémoire de taille 10, avec 16,36 tours en moyenne.
Au-delà, les performances restent quasiment constantes, ce qui confirme que la pondération décroissante limite l'influence des observations anciennes.

**Probabilistic Imitation et Win Stay Lose Shift**
Les résultats de PI sont strictement identiques pour toutes les tailles de mémoire : 100 % de convergence et 259,83 tours en moyenne. WSLS ne converge dans aucune des configurations étudiées.
Ces résultats confirment que ces deux règles sont indépendantes de la capacité de mémoire dans notre protocole, puisqu'elles exploitent uniquement la dernière interaction.

##### 6.2.6 Confrontation aux hypothèses
Les hypothèses initiales sont globalement confirmées. Cependant, une mémoire très courte ne favorise pas nécessairement la convergence. Elle peut au contraire empêcher complètement l'apparition d'un consensus.
Le comportement de WM avec une mémoire de taille 2 constitue le principal résultat inattendu de cette expérience.
L'hypothèse concernant l'indépendance de PI et WSLS vis-à-vis de la mémoire est entièrement confirmée sur les configurations étudiées.

#### 6.3. Modification du voisinage

##### 6.3.1 Hypothèses
Je suppose que la restriction des interactions aux voisins ralentira la convergence globale, car les informations circuleront moins rapidement dans la population.
Des groupes locaux d'agents de même couleur pourraient apparaître et persister, notamment avec SM et HCR.
Je m'attends à ce que WM s'adapte plus rapidement grâce à sa pondération des observations récentes, tandis que PI pourrait nécessiter davantage de tours pour atteindre un consensus.
WSLS pourrait conserver son incapacité à converger, puisque les échanges de couleurs entre agents appariés ne modifient pas leur proportion globale.
L'objectif est d'étudier l'influence de la structure spatiale sur la rapidité et la fiabilité de la convergence.

##### 6.3.2 Implémentation
J'ai ajouté une fonction `grid_pairs()` dans le moteur afin de remplacer l'appariement aléatoire global par un appariement local sur une grille n*n. Chaque agent possède quatre voisins potentiels et sélectionne aléatoirement un voisin disponible. Les bords opposés de la grille sont reliés afin de limiter les effets de bord.
J'ai également adapté la boucle de simulation pour que les agents non appariés conservent leur couleur pendant le tour. Les décisions restent simultanées et reposent uniquement sur les informations locales des agents. Le paramètre `grid` permet de choisir entre les deux environnements sans modifier les règles de décision.

##### 6.3.3 Tests et protocole expérimental
J'ai ajouté six tests unitaires permettant de vérifier l'unicité des appariements, le respect du voisinage torique, la gestion des populations invalides, la reproductibilité, la conservation du nombre d'agents rouges avec WSLS et l'existence d'agents non appariés. L'ensemble des 43 tests a été validé.
Un premier test avec SM, 100 agents et la graine 42 a montré une convergence en 19 tours dans l'environnement aléatoire contre 140 tours dans le voisinage. Le gain moyen est cependant passé de 0,358 à 0,679.
Pour approfondir cette observation, j'ai réalisé une expérience comparative avec les paramètres suivants :

- Populations : 100 et 400 agents.
- Grilles toriques : 10 × 10 et 20 × 20.
- Environnements : aléatoire et voisinage.
- Règles : SM, HCR, PI, WM et WSLS.
- Taille de mémoire : 10.
- Graines : 0 à 99.
- Nombre maximal de tours : 2000.
- Gains symétriques et absence d'agents têtus.
Commande utilisée : `python exp_regles.py --experiment grid`


Les 2000 simulations ont été réalisées en 893,61 secondes. Les résultats sont enregistrés dans `results/modifications/grid.csv`.
Voici quelques captures d'écrans des résultats :

![capture_terminal_voisinage.png](capture_terminal_voisinage.png)
![capture_resultats_voisinage.png](capture_resultats_voisinage.png)


##### 6.3.4 Résultats expérimentaux
**Taux de convergence**

| Règle | N100 aléatoire | N100 grille | N400 aléatoire | N400 grille |
|---|---:|---:|---:|---:|
| SM | 100 % | 79 % | 100 % | 70 % |
| HCR | 100 % | 79 % | 100 % | 70 % |
| PI | 100 % | 100 % | 88 % | 68 % |
| WM | 100 % | 100 % | 100 % | 72 % |
| WSLS | 0 % | 0 % | 0 % | 0 % |

![Taux de convergence](../../figures/modifications/grid_convergence.png)

**Nombre moyen de tours parmi les simulations convergentes**

| Règle | N100 aléatoire | N100 grille | N400 aléatoire | N400 grille |
|---|---:|---:|---:|---:|
| SM | 22,69 | 254,51 | 27,41 | 536,21 |
| HCR | 22,69 | 254,51 | 27,41 | 536,21 |
| PI | 259,83 | 351,47 | 880,88 | 1149,47 |
| WM | 16,36 | 163,45 | 20,22 | 305,81 |
| WSLS | - | - | - | - |

![Temps de convergence](../../figures/modifications/grid_rounds.png)

**Gain moyen par interaction**
| Règle | N100 aléatoire | N100 grille | N400 aléatoire | N400 grille |
|---|---:|---:|---:|---:|
| SM | 0,270 | 0,720 | 0,262 | 0,848 |
| HCR | 0,270 | 0,720 | 0,262 | 0,848 |
| PI | 0,280 | 0,485 | 0,304 | 0,546 |
| WM | 0,233 | 0,622 | 0,232 | 0,817 |
| WSLS | 0,002 | 0,003 | ≈ 0 | ≈ 0 |

##### 6.3.5 Analyse et interprétation
**SM et HCR :** les deux règles produisent toujours des résultats identiques avec les gains symétriques et une même taille de mémoire. Le voisinage ralentit considérablement leur convergence et diminue leur taux de réussite. Avec 400 agents, seulement 70 % des simulations atteignent un consensus contre 100 % dans l'environnement aléatoire. La formation de groupes locaux de couleurs différentes constitue une explication possible de cette difficulté.
**PI :** la règle conserve un taux de convergence de 100 % avec 100 agents malgré la restriction des interactions. Cependant, avec 400 agents, son taux de convergence diminue de 88 % à 68 %. Sa nature probabiliste et la circulation locale des informations peuvent expliquer la lenteur observée.
**WM :** cette règle reste la plus rapide dans les deux environnements. Avec 100 agents, elle atteint systématiquement un consensus en mode voisinage. Toutefois, son taux de convergence diminue à 72 % avec 400 agents, ce qui montre que la pondération des observations récentes ne suffit pas toujours à surmonter les contraintes spatiales.
**WSLS :** aucun consensus n'est atteint. Les agents de couleurs différentes échangent leurs couleurs lorsqu'ils interagissent, tandis que les agents non appariés conservent leur état. Le nombre global d'agents de chaque couleur reste donc constant.
**Influence sur les gains :** le voisinage augmente fortement les gains moyens de SM, HCR, PI et WM. Par exemple, avec 400 agents, le gain moyen de SM passe de 0,262 à 0,848. Ce résultat suggère que les agents peuvent développer une coordination locale efficace sans nécessairement atteindre une coordination globale.

##### 6.3.6 Vérification des hypothèses
Les résultats confirment mon hypothèse concernant le ralentissement de la convergence dans un environnement spatial. WM reste effectivement plus rapide que les autres règles, tandis que PI nécessite davantage de tours. L'absence de convergence de WSLS est également confirmée.
La formation de groupes locaux est une explication cohérente avec les gains élevés et les difficultés de convergence observées. Toutefois, une visualisation spatiale des agents serait nécessaire pour confirmer directement cette hypothèse.

#### 6.4 Introduction des gains asymétriques
##### 6.4.1 Hypothèses
Je suppose que l'introduction de préférences individuelles favorisera la couleur préférée par la majorité des agents, notamment avec HCR, puisque cette règle prend directement en compte les gains obtenus.
Je m'attends à ce que SM et HCR ne soient plus équivalentes, contrairement aux expériences précédentes avec des gains symétriques.
SM et WM devraient rester insensibles à cette modification, car leurs décisions reposent uniquement sur les couleurs observées. PI et WSLS devraient également conserver leur comportement, puisqu'elles distinguent uniquement les gains positifs et négatifs.
Enfin, je suppose qu'une augmentation de la proportion d'agents préférant le rouge augmentera la probabilité d'un consensus rouge avec HCR.

##### 6.4.2 Implémentation
J'ai modifié la classe Payoff afin d'introduire des préférences individuelles. Un agent reçoit un gain de +2 lorsqu'il partage sa couleur préférée avec son partenaire, +1 lorsqu'il partage une couleur non préférée et -1 en cas de désaccord.
Les préférences sont attribuées indépendamment des couleurs initiales grâce à un générateur aléatoire distinct. Ce choix permet de conserver les mêmes conditions aléatoires pour les interactions et les décisions.
J'ai également ajouté un indicateur mesurant la proportion d'agents portant leur couleur préférée à la fin de la simulation.

##### 6.4.3 Tests et difficultés
Les premiers tests manuels, réalisés avec 100 agents et la graine 42, montrent que HCR passe de 19 à 17 tours lorsque 90 % des agents préfèrent le rouge. SM conserve exactement le même comportement avec 19 tours dans les deux configurations.
![capture_premiers_tests_assymetric.png](capture_premiers_tests_assymetric.png)
J'ai ajouté dix cas de tests unitaires permettant de vérifier les gains asymétriques, la reproductibilité, la satisfaction des préférences, la validation des paramètres et l'indépendance des règles insensibles à la valeur des gains.
Une erreur d'importation de la classe Payoff dans le fichier de tests a provoqué trois échecs. Après correction, les 53 tests unitaires ont été validés en 0,90 seconde.
![capture_tests_validés.png](capture_tests_validés.png)

##### 6.4.4 Protocole expérimental
- Population : 100 agents.
- Règles : SM, HCR, PI, WM et WSLS.
- Proportions préférant le rouge : 50 %, 60 %, 70 %, 80 % et 90 %.
- Configuration de référence : gains symétriques.
- Mémoire : 10 observations.
- Graines : 0 à 99.
- Nombre maximal de tours : 2000.
- Appariement : aléatoire.
- Nombre total de simulations : 3000.
Commande utilisée : `python exp_regles.py --experiment assymetric`

Les expérimentations ont duré 170,37 secondes. Les résultats sont enregistrés dans results/modifications/assymetric.csv.

![capture_terminal_assymetric.png](capture_terminal_assymetric.png)

Voici une capture d'ecran de quelques résultats disponibles sur le fichier `results/modifications/assymetric.csv` :
![capture_comparaisons_assymetric.png](capture_comparaisons_assymetric.png)

##### 6.4.5 Résultats
Probabilité d'obtenir un consensus rouge :

| Préférence rouge | SM | HCR | PI | WM | WSLS |
|---|---:|---:|---:|---:|---:|
| Symétrique | 59 % | 59 % | 62 % | 54 % | 0 % |
| 50 % | 59 % | 57 % | 62 % | 54 % | 0 % |
| 60 % | 59 % | 73 % | 62 % | 54 % | 0 % |
| 70 % | 59 % | 79 % | 62 % | 54 % | 0 % |
| 80 % | 59 % | 89 % | 62 % | 54 % | 0 % |
| 90 % | 59 % | 94 % | 62 % | 54 % | 0 % |

![Consensus rouge](../../figures/modifications/asymmetric_red_win.png)

Nombre moyen de tours avant consensus, calculé uniquement sur les simulations ayant convergé :

| Préférence rouge | SM | HCR | PI | WM |
|---|---:|---:|---:|---:|
| Symétrique | 22.69 | 22.69 | 259.83 | 16.36 |
| 50 % | 22.69 | 25.85 | 259.83 | 16.36 |
| 60 % | 22.69 | 23.80 | 259.83 | 16.36 |
| 70 % | 22.69 | 22.99 | 259.83 | 16.36 |
| 80 % | 22.69 | 21.52 | 259.83 | 16.36 |
| 90 % | 22.69 | 19.09 | 259.83 | 16.36 |

Toutes les règles atteignent un consensus dans 100 % des simulations, à l'exception de WSLS qui ne converge jamais dans les configurations étudiées.
Avec 90 % d'agents préférant le rouge, les résultats concernant la satisfaction individuelle et le gain moyen sont les suivants :

| Règle | Satisfaction | Gain moyen |
|---|---:|---:|
| SM | 57.2 % | 0.617 |
| HCR | 85.2 % | 0.780 |
| PI | 59.6 % | 0.634 |
| WM | 53.2 % | 0.554 |
| WSLS | 50.55 % | 0.258 |

![Satisfaction individuelle](../../figures/modifications/asymmetric_satisfaction.png)

##### 6.4.6 Analyse et comparaison avec les hypothèses
Les résultats confirment mes hypothèses. HCR est la seule règle dont les décisions sont influencées par les gains asymétriques. La fréquence des consensus rouges augmente de 57 % à 94 % lorsque la proportion d'agents préférant le rouge passe de 50 % à 90 %.
L'équivalence entre SM et HCR disparaît, car HCR distingue désormais les accords selon leur récompense, tandis que SM considère uniquement les couleurs observées.
Les quatre autres règles conservent, pour chaque graine, le même nombre de tours et le même nombre final d'agents rouges, indépendamment de la proportion étudiée. WSLS conserve notamment son incapacité à atteindre un consensus.
WM reste la règle la plus rapide, mais HCR permet de mieux satisfaire les préférences individuelles. Avec 90 % d'agents préférant le rouge, HCR atteint une satisfaction moyenne de 85,2 %, contre seulement 53,2 % pour WM.
Cette expérience montre que la rapidité de convergence ne suffit pas pour évaluer une règle de coordination. Il est également nécessaire de considérer les intérêts individuels des agents.

##### 6.4.7 Limites
L'expérience utilise une population fixe de 100 agents et une récompense préférentielle fixée à +2. D'autres tailles de population et valeurs de récompense pourraient être étudiées.
L'augmentation du gain moyen doit être interprétée avec prudence, puisque le gain maximal est plus élevé dans l'environnement asymétrique.
Enfin, la satisfaction individuelle est mesurée uniquement à la fin de la simulation et ne représente pas nécessairement la satisfaction des agents pendant toute son exécution.

### 7. Bilan général

#### 7.1 Comparaison globale des règles
Les 14 500 simulations réalisées ont permis d'étudier le comportement de cinq règles de décision dans différents environnements.
La règle Weighted Majority (WM) apparaît comme la plus performante dans l'environnement initial. Elle atteint systématiquement un consensus et présente les temps de convergence les plus faibles parmi les règles étudiées.
Les règles Simple Majority (SM) et Highest Cumulative Reward (HCR) présentent des résultats identiques lorsque les gains sont symétriques.
La règle Probabilistic Imitation (PI) permet généralement d'atteindre un consensus, mais nécessite davantage de tours, particulièrement lorsque la population augmente.
Enfin, la règle Win-Stay Lose-Shift (WSLS) ne permet pas d'atteindre un consensus dans les configurations initiales étudiées, car les agents de couleurs différentes échangent leurs couleurs sans modifier leur répartition globale.

#### 7.2 Influence des modifications
L'introduction d'agents têtus montre qu'une minorité peut orienter le comportement collectif. Avec 15 % d'agents têtus bleus, toutes les règles atteignent systématiquement un consensus bleu dans nos expériences.
L'étude de la mémoire montre qu'une mémoire plus importante n'améliore pas nécessairement la convergence. Une mémoire intermédiaire constitue un meilleur compromis pour certaines règles.
L'introduction d'un voisinage spatial ralentit la convergence et peut empêcher l'apparition d'un consensus global. Les interactions locales limitent la diffusion de l'information dans la population.
Enfin, les gains asymétriques permettent de distinguer HCR des autres règles. Lorsque 90 % des agents préfèrent le rouge, HCR atteint un consensus rouge dans 94 % des simulations, avec une satisfaction moyenne des préférences individuelles de 85,2 %.

#### 7.3 Limites des expérimentations
Les résultats dépendent des paramètres sélectionnés, notamment de la taille des populations, des longueurs de mémoire, des gains et de la limite de 2 000 tours.
L'utilisation de 100 graines par configuration permet de réduire l'influence du hasard, mais ne garantit pas que les résultats soient généralisables à toutes les situations.
Les modifications ont été étudiées séparément. Il serait intéressant d'analyser leurs interactions, par exemple en combinant les agents têtus avec un voisinage spatial.
Enfin, les temps moyens de convergence sont calculés uniquement sur les simulations ayant atteint un consensus. Ils doivent donc être interprétés conjointement avec les taux de convergence.

#### 7.4 Difficultés rencontrées et apprentissages
Ce projet m'a permis de mieux comprendre les mécanismes de coordination dans les systèmes multi-agents.
L'une des principales difficultés a été de distinguer les comportements individuels des comportements émergents à l'échelle de la population. Une règle apparemment pertinente localement ne garantit pas nécessairement une coordination globale, comme le montre WSLS.
La mise en place de tests unitaires, de graines reproductibles et de scripts d'expérimentation a également permis de renforcer la fiabilité et la reproductibilité des résultats.

### 8. Conclusion
L'objectif de ce projet était d'étudier comment une population d'agents autonomes peut parvenir à une coordination collective sans chef ni connaissance globale de son environnement.
Les expérimentations montrent qu'un consensus peut émerger à partir de règles individuelles simples. Cependant, son apparition dépend fortement de la stratégie utilisée, de la mémoire des agents, de la structure des interactions et des préférences individuelles.
Il n'existe donc pas de règle universellement optimale. Weighted Majority se distingue par sa rapidité dans l'environnement initial, tandis que Highest Cumulative Reward présente un intérêt particulier lorsque les agents possèdent des préférences individuelles.
Ce projet met ainsi en évidence l'importance des interactions locales dans l'émergence de comportements collectifs et illustre les possibilités ainsi que les limites de l'auto-organisation dans les systèmes multi-agents.