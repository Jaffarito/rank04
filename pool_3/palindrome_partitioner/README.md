# palindrome_partitioner

**Pool 3 — Découpage minimal en palindromes** · `py_palindrome_partitioner.py` · **Aucun import autorisé dans la correction.**

## Énoncé

Écris une fonction qui retourne le nombre minimum de coupes nécessaires pour partitionner une chaîne en sous-chaînes qui sont toutes des palindromes .

## Signature imposée

```python
def palindrome_partitioner(s: str) -> int:
```

## Contraintes

- Chaîne vide → 0 .
- Si la chaîne est déjà un palindrome → 0 coupe.
- On compte les coupes , pas le nombre de morceaux ( k morceaux = k-1 coupes).

## Exemples (entrée → résultat attendu)

```python
palindrome_partitioner("aab")  # → 1
```

```python
palindrome_partitioner("aba")  # → 0
```

```python
palindrome_partitioner("abcba")  # → 0
```

```python
palindrome_partitioner("abcd")  # → 3
```

```python
palindrome_partitioner("abac")  # → 1
```

```python
palindrome_partitioner("")  # → 0
```

```python
palindrome_partitioner("baabaacd")  # → 3
```

## Correction expliquée

La programmation dynamique calcule pour chaque préfixe son nombre minimal de coupes, en vérifiant les suffixes palindromes.

**Complexité :** Temps O(n³) avec les tranches et inversions Python, mémoire O(n) hors temporaires.

**Point de vigilance :** Une partition en k morceaux demande k−1 coupes. Une chaîne vide nécessite 0 coupe.

[Voir la solution Python](py_palindrome_partitioner.py) · [Retour à l'index](../../README.md)

Source de l'énoncé : [Gitbook-03, Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#palindrome_partitioner). Description rédigée/adaptée pour ce dépôt.
