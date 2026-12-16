# merge_sorted_lists

**Pool 2 — Fusion de listes triées** · `py_merge_sorted_lists.py` · **Aucun import autorisé dans la correction.**

## Énoncé

Écris une fonction qui fusionne N listes triées d'entiers en une seule liste triée par ordre croissant.

## Signature imposée

```python
def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
```

## Contraintes

- Entrée vide ( [] ) → retourner [] .
- Que des listes vides ( [[], []] ) → retourner [] .
- Une seule liste → retourner une copie de cette liste.
- Conserver tous les doublons ; gérer correctement les négatifs.

## Exemples (entrée → résultat attendu)

```python
merge_sorted_lists([[1,3,5],[2,4,6]])  # → [1, 2, 3, 4, 5, 6]
```

```python
merge_sorted_lists([[5],[1,3],[2,4]])  # → [1, 2, 3, 4, 5]
```

```python
merge_sorted_lists([[1,1,2],[2,3,3]])  # → [1, 1, 2, 2, 3, 3]
```

```python
merge_sorted_lists([[],[1,2,3]])  # → [1, 2, 3]
```

```python
merge_sorted_lists([])  # → []
```

```python
merge_sorted_lists([[-5,-1,0],[-3,2,4]])  # → [-5, -3, -1, 0, 2, 4]
```

```python
merge_sorted_lists([[10],[10],[10]])  # → [10, 10, 10]
```

## Correction expliquée

On concatène tous les éléments puis on trie le résultat ; les doublons et valeurs négatives sont conservés.

**Complexité :** Temps O(N log N), espace O(N), avec N égal au nombre total d'éléments.

**Point de vigilance :** Il faut renvoyer une nouvelle liste, même quand une seule sous-liste est fournie.

[Voir la solution Python](py_merge_sorted_lists.py) · [Retour à l'index](../../README.md)

Source de l'énoncé : [Gitbook-03, Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#merge_sorted_lists). Description rédigée/adaptée pour ce dépôt.
