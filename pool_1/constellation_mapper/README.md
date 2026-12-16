# constellation_mapper

**Pool 1 — Grille d'étoiles** · `py_constellation_mapper.py` · **Aucun import autorisé dans la correction.**

## Énoncé

Écris une fonction qui dessine une grille size × size . Chaque étoile est donnée par un couple de coordonnées (ligne, colonne) : on place un * à sa position, et un . partout ailleurs. Le ciel est retourné sous forme de liste de chaînes (une par ligne).

## Signature imposée

```python
def constellation_mapper(stars: list[tuple[int, int]], size: int) -> list[str]:
```

## Contraintes

- Les coordonnées hors grille (≥ size ) sont simplement ignorées.
- Les étoiles en double sur la même case ne changent rien.
- Le couple est (y, x) : la première valeur est la ligne .

## Exemples (entrée → résultat attendu)

```python
constellation_mapper([(0,0),(1,1),(2,2)], 3)  # → ['*..', '.*.', '..*']
```

```python
constellation_mapper([(1,1),(0,1),(2,1),(1,0),(1,2)], 3)  # → ['.*.', '***', '.*.']
```

```python
constellation_mapper([], 2)  # → ['..', '..']
```

```python
constellation_mapper([(0,0),(5,5)], 3)  # → ['*..', '...', '...']
```

## Correction expliquée

On mémorise les coordonnées, puis on parcourt la grille ligne par ligne pour construire chaque chaîne.

**Complexité :** Temps O(size² + nombre d'étoiles), espace O(size² + nombre d'étoiles).

**Point de vigilance :** Une coordonnée est (ligne, colonne), pas (colonne, ligne). Les coordonnées négatives sont également ignorées.

[Voir la solution Python](py_constellation_mapper.py) · [Retour à l'index](../../README.md)

Source de l'énoncé : [Gitbook-03, Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#constellation_mapper). Description rédigée/adaptée pour ce dépôt.
