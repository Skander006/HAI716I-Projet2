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
