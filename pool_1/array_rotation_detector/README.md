# array_rotation_detector

**Pool 1 — Décalage circulaire** · `py_array_rotation_detector.py` · **Aucun import autorisé dans la correction.**

## Énoncé

Écris une fonction qui détermine si arr2 est une rotation de arr1 — c'est-à-dire si on peut obtenir arr2 en faisant « tourner » circulairement les éléments de arr1 .

## Signature imposée

```python
def array_rotation_detector(arr1: list[int], arr2: list[int]) -> bool:
```

## Contraintes

- Des longueurs différentes impliquent forcément False .
- Les deux tableaux doivent contenir exactement les mêmes éléments (mêmes occurrences).
- Deux tableaux identiques sont une rotation valide (rotation de 0).
- Deux tableaux vides retournent True .

## Exemples (entrée → résultat attendu)

```python
array_rotation_detector([1,2,3,4,5], [3,4,5,1,2])  # → True
```

```python
array_rotation_detector([1,2,3,4,5], [4,5,1,2,3])  # → True
```

```python
array_rotation_detector([1,2,3,4,5], [1,2,3,4,5])  # → True
```

```python
array_rotation_detector([1,2,3], [1,3,2])  # → False
```

```python
array_rotation_detector([1,2,3], [1,2])  # → False
```

```python
array_rotation_detector([], [])  # → True
```

## Correction expliquée

On compare chaque décalage possible, ce qui fonctionne même avec des valeurs répétées.

**Complexité :** Temps O(n²), espace supplémentaire O(1).

**Point de vigilance :** Attention : une simple égalité des listes triées ne suffit pas à prouver qu'il s'agit d'une rotation.

[Voir la solution Python](py_array_rotation_detector.py) · [Retour à l'index](../../README.md)

Source de l'énoncé : [Gitbook-03, Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#array_rotation_detector). Description rédigée/adaptée pour ce dépôt.
