# sliding_window_maximum

**Pool 4 — Maximum sur fenêtre glissante** · `py_sliding_window_maximum.py` · **Aucun import autorisé dans la correction.**

## Énoncé

Écris une fonction qui fait glisser une fenêtre de taille k sur le tableau et retourne, pour chaque position, le maximum de la fenêtre.

## Signature imposée

```python
def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
```

## Contraintes

- Tableau vide → retourner [] .
- k <= 0 ou k > len(nums) → entrée invalide → retourner [] .
- Il y a len(nums) - k + 1 positions de fenêtre.

## Exemples (entrée → résultat attendu)

```python
sliding_window_maximum([1,3,-1,-3,5,3,6,7], 3)  # → [3, 3, 5, 5, 6, 7]
```

```python
sliding_window_maximum([1,2,3,4,5], 2)  # → [2, 3, 4, 5]
```

```python
sliding_window_maximum([5,4,3,2,1], 1)  # → [5, 4, 3, 2, 1]
```

```python
sliding_window_maximum([1,2,3], 3)  # → [3]
```

```python
sliding_window_maximum([1,2,3], 4)  # → []
```

```python
sliding_window_maximum([], 2)  # → []
```

```python
sliding_window_maximum([1,2,3], 0)  # → []
```

## Correction expliquée

On parcourt chaque fenêtre contiguë de longueur k, puis on ajoute son maximum au résultat.

**Complexité :** Temps O(n×k), espace O(n) pour le résultat.

**Point de vigilance :** La dernière fenêtre commence à l'indice len(nums) - k ; toute taille de fenêtre invalide donne [].

[Voir la solution Python](py_sliding_window_maximum.py) · [Retour à l'index](../../README.md)

Source de l'énoncé : [Gitbook-03, Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#sliding_window_maximum). Description rédigée/adaptée pour ce dépôt.
