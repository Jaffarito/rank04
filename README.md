# Exam Rank 04 — Python

Recueil de **7 exercices répartis sur 4 pools** : énoncés, corrections expliquées et tests. Les fichiers de correction respectent la contrainte **aucun import**.

> **Source des énoncés** : [Gitbook-03, section Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#accueil_04) ([dépôt](https://github.com/thorfinn61/Gitbook-03)). Les textes sont reformulés et les solutions ont été revues pour traiter les cas limites.

| Pool | Exercice | Correction |
| --- | --- | --- |
| 1 | [array_rotation_detector](pool_1/array_rotation_detector/README.md) | [Python](pool_1/array_rotation_detector/py_array_rotation_detector.py) |
| 1 | [constellation_mapper](pool_1/constellation_mapper/README.md) | [Python](pool_1/constellation_mapper/py_constellation_mapper.py) |
| 2 | [list_intersection_finder](pool_2/list_intersection_finder/README.md) | [Python](pool_2/list_intersection_finder/py_list_intersection_finder.py) |
| 2 | [merge_sorted_lists](pool_2/merge_sorted_lists/README.md) | [Python](pool_2/merge_sorted_lists/py_merge_sorted_lists.py) |
| 3 | [package_dependency_resolver](pool_3/package_dependency_resolver/README.md) | [Python](pool_3/package_dependency_resolver/py_package_dependency_resolver.py) |
| 3 | [palindrome_partitioner](pool_3/palindrome_partitioner/README.md) | [Python](pool_3/palindrome_partitioner/py_palindrome_partitioner.py) |
| 4 | [sliding_window_maximum](pool_4/sliding_window_maximum/README.md) | [Python](pool_4/sliding_window_maximum/py_sliding_window_maximum.py) |

## Exécution

Chaque correction contient une **fonction sans effet de bord** ; elle n'affiche rien lors d'un import. Pour tester tout le projet depuis la racine :

```bash
python3 -m unittest discover -s tests -v
```

Python **3.9+** conseillé, à cause des annotations de types `list[int]` et `dict[str, ...]`.

## Précisions

- Certains énoncés comportent des contraintes potentiellement contradictoires. Pour `list_intersection_finder`, **une unique liste est renvoyée telle quelle en copie**, même avec des doublons, conformément à la consigne spécifique du support.
- `package_dependency_resolver` installe **par lots** tous les paquets prêts à chaque étape, chaque lot trié alphabétiquement, comme dans le support.
- Les noms et signatures des fonctions sont préservés.
- Ces corrigés sont un **support de révision**, pas des sujets officiels garantis pour toutes les sessions d'examen.
