# list_intersection_finder

**Pool 2 — Intersection ordonnée de listes** · `py_list_intersection_finder.py` · **Aucun import autorisé dans la correction.**

## Énoncé

Écris une fonction qui retourne l' intersection de plusieurs listes : les éléments présents dans toutes les listes, sans doublon, en conservant l'ordre d'apparition dans la première liste.

## Signature imposée

```python
def list_intersection_finder(lists: list[list[int]]) -> list[int]:
```

## Contraintes

- Liste de listes vide → retourner [] .
- Si une seule liste est fournie, la retourner telle quelle.
- Une liste interne vide rend l'intersection vide.
- Pas de doublon dans le résultat.

## Exemples (entrée → résultat attendu)

```python
list_intersection_finder([[1,2,3],[2,3,4],[2,3,5]])  # → [2, 3]
```

```python
list_intersection_finder([[1,2,3,4],[2,4,6,8],[4,8,12]])  # → [4]
```

```python
list_intersection_finder([[1,2,3],[4,5,6]])  # → []
```

```python
list_intersection_finder([[1,1,2,3],[1,2,2,3],[1,2,3,3]])  # → [1, 2, 3]
```

```python
list_intersection_finder([])  # → []
```

```python
list_intersection_finder([[1,2,3],[]])  # → []
```

```python
list_intersection_finder([[5]])  # → [5]
```

## Correction expliquée

On parcourt la première liste et on garde une valeur si elle figure dans toutes les autres et n'est pas déjà présente.

**Complexité :** Avec les recherches linéaires, temps potentiellement quadratique ou supérieur selon la taille des listes.

**Point de vigilance :** Le support demande explicitement de renvoyer une liste unique telle quelle. Cela peut conserver les doublons malgré la règle générale « sans doublon ».

[Voir la solution Python](py_list_intersection_finder.py) · [Retour à l'index](../../README.md)

Source de l'énoncé : [Gitbook-03, Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#list_intersection_finder). Description rédigée/adaptée pour ce dépôt.
