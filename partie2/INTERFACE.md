# Interface commune – Partie 2, sujet B (jeu du tee-shirt)

Ce fichier est le contrat entre `engine.py` (Abdellah) et `rules.py` (Skander).
Il est figé après validation : on ne le change qu'après accord des deux.

## Règle du prof : pas de mémoire globale

Chaque agent n'a que **sa propre mémoire**, remplie avec **ce qu'il a vu lui-même**.
Une règle reçoit **un seul agent** : elle ne voit jamais les autres agents, ni le nombre
total de rouges, ni aucune information partagée par toute la population.
Le moteur compte les couleurs uniquement pour **mesurer** (consensus, résultats), jamais pour décider.

## L'agent

```python
agent.color      # "R" ou "B"
agent.memory     # liste de (ma_couleur, couleur_partenaire, gain), plus récents à la fin
agent.mem_len    # entier, ou None = mémoire illimitée
agent.stubborn   # True si l'agent ne change jamais de couleur
agent.pref       # couleur préférée ("R", "B") ou None (gains asymétriques)
```

## Une règle de mise à jour

```python
def regle(agent, rng, pay) -> "R" ou "B"
```

- `agent` : l'agent qui décide (sa couleur et sa mémoire seulement)
- `rng` : le générateur aléatoire de la partie (`random.Random`), pour que tout soit reproductible
- `pay` : les gains du jeu

```python
pay.value(agent, couleur)   # gain d'un accord sur cette couleur pour cet agent
pay.miss                    # gain d'un désaccord (-1)
```

Toutes les règles sont rangées dans `rules.RULES`, un dictionnaire `nom -> fonction`.

## Fonctions de mémoire (dans `rules.py`)

```python
remember(agent, entree)      # ajoute une observation, coupe à mem_len
maybe_reset(agent, rng, p)   # efface la mémoire avec probabilité p
```

## Un tour de jeu (dans `engine.py`)

1. On forme des paires au hasard (si N est impair, un agent ne joue pas ce tour).
2. Chaque agent gagne `pay.value(agent, couleur)` si son partenaire a la même couleur, `pay.miss` sinon.
3. Chaque agent qui a joué fait `remember(agent, (ma_couleur, couleur_partenaire, gain))`.
4. Tous les agents choisissent leur nouvelle couleur **en même temps**, avec la règle.
5. Chaque agent fait `maybe_reset(agent, rng, reset)`.

## La simulation

```python
simulate(rule, n, seed, max_rounds=2000, mem_len=None, stubborn=0.0, stubborn_color="B",
         mem_choices=None, reset=0.0, grid=False, asym=0.0, asym_high=2.0) -> dict
```

- `rule` : nom d'une règle de `rules.RULES`, ou une fonction
- `n` : nombre d'agents ; `seed` : graine (même graine = même partie)
- `max_rounds` : nombre maximal de tours si la partie ne converge pas
- `mem_len` : longueur de la mémoire (None = illimitée)
- `stubborn`, `stubborn_color` : part des agents têtus et leur couleur
- `mem_choices` : liste de longueurs de mémoire tirées au hasard pour chaque agent
- `reset` : probabilité de remise à zéro de la mémoire à chaque tour
- `grid` : agents sur une grille (voisinage)
- `asym`, `asym_high` : part des agents qui préfèrent le rouge, et gain de leur accord préféré

Clés du résultat :

```python
{"converged": bool, "rounds": int, "winner": "R" / "B" / None,
 "init_red": int, "final_red": int, "mean_gain": float,
 "history": [nombre de rouges au départ, puis après chaque tour],
 "colors": "RRBRB..." (couleur finale de chaque agent, dans l'ordre)}
```

Détails du moteur pour l'étape 3 :

- **Têtus** : `round(stubborn * n)` agents tirés au hasard portent `stubborn_color` et ne changent jamais
  (le moteur ignore la règle pour eux, `agent.stubborn = True`).
- **Mémoire** : avec `mem_choices`, chaque agent tire sa longueur de mémoire dans la liste.
- **Voisinage** : tore √N × √N (N carré parfait), 4 voisins ; chaque agent est apparié à un voisin libre
  tiré au hasard, sinon il ne joue pas ce tour.
- **Gains asymétriques** : `round(asym * n)` agents préfèrent le rouge, les autres le bleu ;
  accord sur sa couleur préférée = `asym_high`, autre accord = 1, désaccord = -1.
