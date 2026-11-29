# Journal de bord — Abdellah DORBANE

HAI716I, Projet 2 (partie 2), sujet B : le jeu du tee-shirt.
Binôme : Skander SAAFI. On a travaillé ensemble sur le même ordinateur, mais on a chacun notre journal. Langage : Python.

---

## 1. Protocole

| Paramètre | Valeur | Pourquoi |
|---|---|---|
| Couleur de départ | rouge ou bleu au hasard (une chance sur deux) | c'est ce que dit l'énoncé |
| Gains | +1 si même couleur que le partenaire, −1 sinon | c'est le jeu du cours |
| Paires | tirées au hasard à chaque tour ; si N est impair, un agent ne joue pas | énoncé |
| Mise à jour | tout le monde change en même temps, à la fin du tour | pour que personne ne profite de la décision d'un autre dans le même tour |
| Mémoire | chaque agent retient seulement ce qu'il a vu lui-même : sa couleur, celle de son partenaire et son gain | le prof a interdit une mémoire globale partagée |
| Taille de la mémoire | les 10 dernières rencontres | la même pour toutes les règles, sinon la comparaison n'est pas juste |
| Tours maximum | 2000 | il faut bien arrêter les parties qui ne convergent pas ; et certaines parties lentes convergent après plus de 1900 tours, donc on ne pouvait pas mettre beaucoup moins |
| Tailles de population | 10, 50, 100, 200, 500 | pour voir si ça devient plus dur quand il y a plus d'agents |
| Graines | 0 à 99 pour chaque cas | 100 parties par cas, c'est assez pour voir une tendance, et on peut tout relancer à l'identique |
| Étape 3 | têtus, mémoire, voisinage, gains asymétriques | on est en binôme, donc l'énoncé demande les quatre |

Toutes les commandes se lancent depuis le dossier `partie2`. Comme les graines sont fixées, la même commande redonne exactement les mêmes chiffres.

---

## 2. Le point de départ (27/11)

Le sujet B reprend le jeu du tee-shirt du cours 5. Chaque agent a un tee-shirt rouge et un bleu. À chaque tour, on fait des paires au hasard, chacun voit seulement la couleur de son partenaire, et il gagne s'ils ont la même. Après le tour, chacun garde sa couleur ou change, selon sa règle. Le but, c'est que tout le monde finisse avec la même couleur, sans chef et sans que personne voie toute la population.

Ce qui m'a intéressé, c'est qu'aucun agent ne sait combien il y a de rouges et de bleus. Il ne voit que ses partenaires. Donc la question, c'est : est-ce qu'une règle qui utilise seulement ce que l'agent voit autour de lui suffit pour que tout le monde se mette d'accord ? Et si oui, quelle règle marche le mieux ?

Pour comparer, on regarde trois choses : est-ce que la partie converge (tout le monde de la même couleur avant 2000 tours), en combien de tours, et quelle couleur gagne.

---

## 3. Étape 1 — Les règles du cours

### 3.1. La majorité simple (SM)

L'agent regarde dans sa mémoire les couleurs de ses derniers partenaires. S'il a vu plus de rouges, il passe au rouge ; plus de bleus, il passe au bleu ; s'il y a égalité, il garde sa couleur. C'est la première règle qu'on a vue au cours 5 (Shoham et Tennenholtz).

Pour moi, elle devait bien marcher quand les agents sont bien mélangés : si une couleur est un peu plus nombreuse, chacun la voit un peu plus souvent, il la prend, et l'écart grandit. Par contre, elle devrait moins bien marcher si un agent ne voit qu'une petite partie de la population, parce que ce qu'il voit ne représente plus la vraie majorité.

### 3.2. La plus forte récompense cumulée (HCR)

L'agent additionne les gains qu'il a eus avec chaque couleur sur ses 10 dernières rencontres, et il prend la couleur qui lui a rapporté le plus. Au cours, c'est la règle présentée comme la meilleure : elle converge presque sûrement, elle reste stable et personne n'y perd.

Je pensais qu'elle marcherait pour la même raison que la majorité : la couleur la plus répandue, c'est aussi celle qui rapporte le plus. La différence avec SM devrait se voir seulement si les gains ne sont pas les mêmes pour tout le monde.

### 3.3. Ce qu'on a observé

Commande : `python exp_regles.py --experiment comparison` (5 règles, 5 tailles, graines 0 à 99, mémoire 10, 2000 tours max). Les résultats sont dans `results/regles/comparison.csv`.

Les deux règles convergent à chaque fois (500 parties sur 500), et assez vite :

| Population | 10 | 50 | 100 | 200 | 500 |
|---|---:|---:|---:|---:|---:|
| Tours moyens, SM et HCR | 10,1 | 18,6 | 22,7 | 24,9 | 27,9 |

Plus il y a d'agents, plus c'est long, mais ça augmente très doucement : avec 50 fois plus d'agents (de 10 à 500), on n'a même pas trois fois plus de tours.

Une partie avec la majorité simple, tour par tour : 20 agents, 12 rouges au départ, et au tour 9 tout le monde est rouge.

![Une partie avec la majorité simple](etape1_une_partie.png)

Les 100 parties avec 100 agents (graines 0 à 99) :

![Majorité simple, 100 parties](etape1_majorite_simple.png)

Un truc m'a surpris : SM et HCR donnent exactement les mêmes résultats, partie par partie. Au début je pensais à une erreur, mais en fait c'est logique avec les gains : avec +1 quand on est d'accord et −1 sinon, la couleur qui a le plus rapporté, c'est forcément celle qu'on a le plus vue chez ses partenaires. Donc les deux règles prennent toujours la même décision.

### 3.4. Quelle couleur gagne ?

Sur les 500 parties, le rouge gagne 265 fois et le bleu 235 fois. Aucune couleur n'est avantagée, ce qui est normal : dans le jeu, rien ne fait la différence entre le rouge et le bleu.

Par contre, ça ne veut pas dire que le gagnant est tiré au hasard. J'ai regardé quelle couleur était majoritaire au départ (sans compter les parties qui commencent à égalité) : elle gagne dans 419 parties sur 448, donc 93,5 %. En gros, la couleur qui gagne, c'est presque toujours celle qui avait un petit avantage au premier tour. Si le rouge et le bleu gagnent chacun environ une fois sur deux, c'est juste parce que le tirage de départ avantage l'un ou l'autre une fois sur deux.

On voit la même chose sur la capture du 3.3 (100 agents) : la majorité de départ gagne 82 fois sur les 90 parties qui ne commencent pas à égalité.

---

## 4. Étape 2 — De nouvelles règles

### 4.1. Les trois règles qu'on a ajoutées

**Imitation probabiliste (PI).** Si l'agent a perdu son dernier tour, il prend la couleur de son partenaire, mais seulement une fois sur deux ; sinon il garde la sienne. L'idée vient de l'imitation : on copie l'autre quand ça n'a pas marché, mais pas à chaque fois. Elle regarde seulement la dernière rencontre. Je pensais qu'elle allait converger, mais lentement, parce que l'agent change à cause d'une seule personne, sans tenir compte de la majorité.

**Majorité pondérée (WM).** C'est la majorité simple, mais les rencontres récentes comptent plus que les vieilles : la dernière compte 1, celle d'avant 0,7, puis 0,49, etc. L'idée, c'est d'oublier petit à petit le début de la partie, quand les couleurs étaient encore mélangées. Je pensais qu'elle serait plus rapide que SM, mais qu'avec une mémoire très courte elle risquait de réagir trop vite à une seule rencontre.

**Win-Stay Lose-Shift (WSLS).** Si l'agent a gagné, il garde sa couleur ; s'il a perdu, il prend celle de son partenaire. C'est la stratégie « Pavlov » du dilemme du prisonnier (Nowak et Sigmund). On pensait déjà qu'elle allait bloquer, pour la raison que j'explique en 4.3.

### 4.2. Comparaison des cinq règles

Même commande et mêmes paramètres qu'en 3.3.

| Règle | Parties convergées | Tours moyens (N = 100) | Tours moyens (N = 500) |
|---|---:|---:|---:|
| SM | 500 / 500 | 22,7 | 27,9 |
| HCR | 500 / 500 | 22,7 | 27,9 |
| PI | 482 / 500 | 259,8 | 969,6 |
| WM | 500 / 500 | 16,4 | 21,0 |
| WSLS | 0 / 500 | — | — |

La plus rapide, c'est la majorité pondérée, pour toutes les tailles (8,6 tours avec 10 agents, 21 tours avec 500). Comme elle oublie le début de la partie, les agents suivent plus vite la couleur qui est en train de gagner.

Les plus sûres, ce sont SM, HCR et WM : elles convergent à chaque fois. Elles se basent sur plusieurs rencontres, donc une seule mauvaise rencontre ne suffit pas à faire changer un agent.

L'imitation probabiliste est lente et pas très fiable. Elle converge toujours jusqu'à 200 agents, mais avec 500 agents elle rate 18 parties sur 100, et il lui faut presque 1000 tours en moyenne. En plus, elle ne suit pas la majorité de départ : celle-ci gagne seulement dans 52 % des parties. Comme chaque agent copie une seule personne, la population part un peu dans tous les sens jusqu'à ce qu'une couleur disparaisse.

![Majorité pondérée, 100 parties](etape2_majorite_ponderee.png)

![Imitation probabiliste, 100 parties](etape2_imitation.png)

Sur ces deux captures (100 agents, graines 0 à 99), la majorité pondérée converge en 16,4 tours et suit la majorité de départ 84 fois sur 90 ; l'imitation probabiliste met 259,8 tours et ne la suit que 47 fois sur 90.

### 4.3. WSLS ne converge jamais

WSLS n'arrive à aucun consensus, sur les 500 parties. Quand un rouge rencontre un bleu, les deux ont perdu, donc les deux changent en même temps : le rouge devient bleu et le bleu devient rouge. En fait ils échangent juste leurs couleurs, et le nombre de rouges ne bouge pas. Les paires de même couleur ne changent rien non plus. Donc le nombre de rouges reste bloqué à sa valeur du départ, pour toujours.

![WSLS ne converge jamais](etape2_wsls.png)

---

## 5. Étape 3 — Modifier le jeu

### 5.1. Les agents têtus

**Ma prédiction (écrite avant de lancer).** Je pense que dès qu'il y a au moins un agent têtu bleu, le consensus rouge devient impossible, puisque cet agent ne change jamais. S'il y a un consensus, ce sera donc forcément le bleu. Avec SM, HCR et WM, je m'attends à ce que quelques têtus ne suffisent pas, car ils seront noyés dans la majorité rouge. Il faudrait atteindre un certain seuil pour que la population bascule vers le bleu. Avec PI et WSLS, un seul têtu pourrait suffire, car un agent peut changer de couleur dès qu'il en croise un, mais ce sera sûrement lent. Plus il y a de têtus, plus la convergence devrait être rapide.

**Comment refaire.** `python exp_regles.py --experiment stubborn` : 100 agents, 0, 1, 2, 5, 10, 15 ou 20 % de têtus bleus, mémoire 10, graines 0 à 99, 2000 tours max. Résultats dans `results/modifications/stubborn.csv`.

**Ce qu'on a observé.** Pourcentage de parties qui finissent toutes bleues :

| Têtus | SM / HCR | PI | WM | WSLS |
|---|---:|---:|---:|---:|
| 0 % | 41 % | 38 % | 46 % | 0 % |
| 1 % | 59 % | 100 % | 60 % | 100 % |
| 2 % | 65 % | 100 % | 75 % | 100 % |
| 5 % | 85 % | 100 % | 96 % | 100 % |
| 10 % | 99 % | 100 % | 100 % | 100 % |
| 20 % | 100 % | 100 % | 100 % | 100 % |

Nombre de tours moyen pour arriver au bleu : avec 1 % de têtus, 21,9 pour SM, 260 pour PI et 442 pour WSLS ; avec 20 %, 10,7 pour SM, 30 pour PI et 19,1 pour WSLS.

**Est-ce que j'avais raison ?** Presque sur tout. Aucune partie ne finit rouge dès qu'il y a un têtu bleu. Pour SM, HCR et WM, il faut bien un seuil : avec 1 % de têtus, 4 parties sur 10 restent bloquées, avec tous les agents normaux en rouge et le têtu tout seul en bleu. Il faut à peu près 10 % de têtus pour que le bleu gagne presque à chaque fois. WM bascule plus tôt que SM (96 % contre 85 % avec 5 % de têtus), sûrement parce qu'elle oublie plus vite la majorité rouge du début.

Pour PI et WSLS, un seul têtu suffit à chaque fois, et c'est lent au début, comme je pensais. Le résultat qui m'a le plus marqué, c'est WSLS : sans têtu elle ne converge jamais, et avec un seul têtu elle converge à tous les coups. Quand un rouge croise le têtu, seul le rouge change. Du coup le nombre de rouges ne peut plus que baisser, et le blocage de l'étape 2 n'existe plus. Et pour toutes les règles, plus il y a de têtus, plus ça va vite.

### 5.2. La mémoire

**Ma prédiction (écrite avant de lancer).** Pour moi, la mémoire agit comme un frein. Si elle est trop courte, les agents changent d'avis trop vite et risquent juste d'échanger leurs couleurs sans jamais converger. Si elle est trop longue, ils gardent des observations du début qui ne sont plus utiles, ce qui devrait ralentir la convergence. Je m'attends donc à ce qu'une mémoire moyenne donne les meilleurs résultats. Pour WM, je pense qu'au-delà d'une certaine taille, ça ne changera plus rien, car les vieilles observations comptent presque pas. PI et WSLS ne devraient pas être touchées, puisqu'elles utilisent seulement la dernière interaction.

**Comment refaire.** `python exp_regles.py --experiment memory` : 100 agents, mémoire de 1, 2, 5, 10, 20, 50 rencontres ou illimitée, graines 0 à 99, 2000 tours max. Résultats dans `results/modifications/memory.csv`.

**Ce qu'on a observé.**

| Mémoire | 1 | 2 | 5 | 10 | 20 | 50 | illimitée |
|---|---:|---:|---:|---:|---:|---:|---:|
| SM / HCR : convergées | 0 % | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| SM / HCR : tours moyens | — | 19,4 | **18,5** | 22,7 | 24,7 | 26,0 | 26,1 |
| WM : convergées | 0 % | 0 % | 100 % | 100 % | 100 % | 100 % | 100 % |
| WM : tours moyens | — | — | 17,0 | **16,4** | 16,5 | 16,5 | 16,5 |

PI converge à chaque fois en 259,8 tours, quelle que soit la mémoire. WSLS ne converge jamais, quelle que soit la mémoire.

**Est-ce que j'avais raison ?** Dans les grandes lignes, oui : trop court, ça bloque ; trop long, ça ralentit ; et c'est une mémoire moyenne qui marche le mieux (5 rencontres pour SM et HCR, 10 pour WM). Avec une seule rencontre en mémoire, SM, HCR et WM copient juste leur dernier partenaire, et on retombe sur le blocage de WSLS. Au-dessus de 20 rencontres, WM ne change plus du tout, et PI et WSLS ne bougent pas, comme prévu.

Par contre, je ne m'attendais pas à ce que WM bloque avec deux rencontres, alors que SM marche déjà très bien avec deux. En fait, avec deux rencontres, la plus récente compte 1 et l'autre 0,7 : c'est toujours la dernière qui gagne, donc WM revient à « copier son dernier partenaire ». Je n'avais pas pensé que le poids pouvait annuler la mémoire comme ça.

![Majorité pondérée avec une mémoire de 2](memoire_wm_2.png)

### 5.3. Le voisinage

**Ma prédiction (écrite avant de lancer).** Sur une grille, une couleur doit passer de voisin en voisin, donc je pense que la convergence sera beaucoup plus lente, surtout avec plus d'agents. Je m'attends à voir apparaître des groupes de même couleur qui pourraient se bloquer, par exemple une bande rouge à côté d'une bande bleue. Dans ce cas, certaines simulations ne convergeront jamais. Par contre, le gain moyen devrait augmenter, puisque les agents jouent surtout avec des voisins de leur couleur. WSLS ne devrait toujours pas converger, car les échanges de couleurs ne changent pas le nombre de rouges.

**Comment refaire.** `python exp_regles.py --experiment grid` : 100 agents (grille 10 × 10) et 400 agents (grille 20 × 20). Les bords se rejoignent et chaque agent a 4 voisins. À chaque tour, un agent joue avec un voisin libre tiré au hasard ; s'il n'en reste plus, il ne joue pas ce tour. Mémoire 10, graines 0 à 99, 2000 tours max, et on compare avec le mélange au hasard. Résultats dans `results/modifications/grid.csv`.

**Ce qu'on a observé.**

| Règle | Mélange, N = 100 | Grille, N = 100 | Mélange, N = 400 | Grille, N = 400 |
|---|---|---|---|---|
| SM / HCR | 100 % en 22,7 tours | 79 % en 254,5 tours | 100 % en 27,4 tours | 70 % en 536,2 tours |
| PI | 100 % en 259,8 tours | 100 % en 351,5 tours | 88 % en 880,9 tours | 68 % en 1149,5 tours |
| WM | 100 % en 16,4 tours | 100 % en 163,4 tours | 100 % en 20,2 tours | 72 % en 305,8 tours |
| WSLS | 0 % | 0 % | 0 % | 0 % |

Gain moyen par rencontre pour SM : 0,27 en mélange contre 0,72 sur la grille avec 100 agents, et 0,26 contre 0,85 avec 400 agents.

![Majorité simple sur la grille](voisinage_majorite_simple.png)

Sur cette capture (100 agents en grille 10 × 10, graines 0 à 99), 79 parties convergent, en 254,5 tours en moyenne, contre 100 parties en 22,7 tours quand les agents sont mélangés.

**Est-ce que j'avais raison ?** Oui. Sur la grille, il faut au moins dix fois plus de tours, et c'est encore pire avec 400 agents. Certaines parties ne convergent jamais : jusqu'à 30 % avec 400 agents. Le gain moyen est presque trois fois plus grand sur la grille, et WSLS reste bloquée.

Quand on met ces deux résultats ensemble, ça colle avec les groupes que j'imaginais : les agents gagnent beaucoup, donc ils sont presque toujours d'accord avec leurs voisins, et pourtant toute la population n'arrive pas à se mettre d'accord. Chacun est bien coordonné autour de lui, mais des zones de couleurs différentes se touchent. On n'a pas dessiné la grille à la fin, donc je ne peux pas dire à coup sûr que ce sont des bandes ; mais c'est l'explication qui colle le mieux avec les chiffres. Et même sur la grille, WM reste la plus rapide.

### 5.4. Les gains asymétriques

**Ma prédiction (écrite avant de lancer).** Je pense que le rouge sera avantagé, mais seulement avec HCR. C'est la seule règle qui additionne les gains, donc pour les 70 % d'agents qui préfèrent le rouge, un accord rouge (+2) pèsera plus qu'un accord bleu (+1). HCR devrait finir plus souvent sur le rouge, mais pas toujours, car les couleurs du départ comptent encore. SM et HCR ne devraient donc plus donner les mêmes résultats.

Pour les autres règles, rien ne devrait changer. SM et WM regardent seulement les couleurs, pas les gains. PI et WSLS regardent juste si l'agent a gagné ou perdu, et +1 ou +2 c'est toujours gagné. WSLS ne devrait donc toujours pas converger.

**Comment refaire.** `python exp_regles.py --experiment assymetric` : 100 agents. Une part q des agents préfère le rouge et les autres le bleu, avec q = 0 (personne n'a de préférence), 0,5, 0,6, 0,7, 0,8 et 0,9. Un accord sur sa couleur préférée rapporte 2, l'autre accord 1, un désaccord −1, comme le jeu cinéma / concert du cours 4. Mémoire 10, graines 0 à 99, 2000 tours max. Résultats dans `results/modifications/assymetric.csv`.

**Ce qu'on a observé.** Avec HCR, toutes les parties convergent, et plus il y a d'agents qui préfèrent le rouge, plus il y a de parties qui finissent rouges :

| q (préfèrent le rouge) | 0 | 0,5 | 0,6 | 0,7 | 0,8 | 0,9 |
|---|---:|---:|---:|---:|---:|---:|
| HCR : parties rouges | 59 % | 57 % | 73 % | 79 % | 89 % | 94 % |
| HCR : tours moyens | 22,7 | 25,9 | 23,8 | 23,0 | 21,5 | 19,1 |

Pour SM, WM, PI et WSLS, les parties sont exactement les mêmes que sans préférence, peu importe q : même couleur gagnante, même nombre de tours (59 parties rouges en 22,7 tours pour SM, aucun consensus pour WSLS). La seule chose qui change, c'est le gain moyen, puisque certains accords rapportent 2 maintenant.

![HCR avec 90 % d'agents qui préfèrent le rouge](gains_hcr_q09.png)

![SM avec 90 % d'agents qui préfèrent le rouge](gains_sm_q09.png)

Sur ces deux captures (q = 0,9, graines 0 à 99), HCR finit rouge 94 fois sur 100, alors que SM donne exactement le même résultat que sans préférence : 59 rouges et 41 bleus.

**Est-ce que j'avais raison ?** Oui. Le rouge est avantagé seulement avec HCR, et d'autant plus que q est grand, mais pas à chaque fois : il reste 6 parties bleues avec 90 % d'agents qui préfèrent le rouge. SM et HCR ne donnent plus les mêmes résultats. Les autres règles ne bougent pas du tout, et WSLS ne converge toujours pas.

Deux choses que je n'avais pas prévues. D'abord, avec HCR, la préférence compte plus que la majorité de départ : sur la capture, la majorité de départ ne gagne plus que 55 fois sur 90, contre 82 fois sans préférence. Ensuite, pour q = 0,5 (la moitié préfère le rouge, l'autre moitié le bleu), HCR devient un peu plus lente (25,9 tours au lieu de 22,7) : chaque camp tire vers sa couleur et résiste plus longtemps avant de céder. Quand presque tout le monde préfère le rouge (q = 0,9), au contraire, elle va plus vite (19,1 tours).

---

## 6. Impasses

**Copier son partenaire.** La première règle à laquelle on pense, « je prends la couleur de mon partenaire », ne converge jamais : dans une paire rouge–bleu, les deux changent en même temps et échangent juste leurs couleurs. C'est le même problème que WSLS (4.3). Pour que ça converge, il ne faut pas qu'une rencontre fasse changer les deux agents à chaque fois : soit on copie seulement une fois sur deux (PI), soit on se base sur plusieurs rencontres (SM, HCR, WM).

**Une mémoire trop courte.** Avec une seule rencontre en mémoire pour SM, HCR et WM, et deux pour WM, on retombe sur ce même blocage (5.2). Retenir plus d'une rencontre, ce n'est pas un détail : c'est ce qui permet de converger.

**Le voisinage ne converge pas toujours.** Sur la grille, 2000 tours ne suffisent pas pour 21 à 30 % des parties avec SM et HCR. On a gardé cette limite pour pouvoir comparer avec le mélange ; avec plus de tours, certaines finiraient peut-être, mais d'autres ont l'air de rester bloquées en zones.

---

## 7. Bilan

### 7.1. Ce que j'ai appris

On peut arriver à une convention sans chef, avec des règles où chacun ne voit que ses partenaires, mais pas avec n'importe quelle règle. Les règles qui se basent sur plusieurs rencontres (majorité simple, récompense cumulée, majorité pondérée) convergent toujours quand les agents sont mélangés, et en peu de tours. Celles qui réagissent à une seule rencontre sont soit lentes (imitation probabiliste), soit bloquées (WSLS).

La couleur qui gagne, ce n'est pas vraiment une question de couleur : c'est presque toujours celle qui avait un petit avantage au départ. Un petit écart au premier tour décide de toute la suite.

### 7.2. Ce que les modifications ont montré

Une petite minorité qui ne change jamais peut imposer sa couleur à tout le monde, à condition d'être assez nombreuse pour les règles de majorité. La mémoire doit être moyenne : trop courte, ça bloque ; trop longue, ça ralentit. Quand on ne voit que ses voisins, chacun est bien coordonné autour de lui, mais toute la population a beaucoup plus de mal à se mettre d'accord. Et quand les gains ne sont plus les mêmes pour tout le monde, seule la règle qui regarde les gains (HCR) en tient compte : la couleur préférée par le plus d'agents devient alors celle qui gagne le plus souvent.

### 7.3. Mes prédictions

Mes prédictions sur les têtus, le voisinage et les gains se sont vérifiées. Pour les gains, je n'avais pas prévu que la préférence passe devant la majorité de départ, ni que HCR ralentisse quand les deux camps sont de la même taille. Sur la mémoire, j'avais le bon schéma général, mais je n'avais pas prévu que la majorité pondérée bloque avec une mémoire de deux rencontres.
