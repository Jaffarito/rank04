# package_dependency_resolver

**Pool 3 — Ordre d'installation de paquets** · `py_package_dependency_resolver.py` · **Aucun import autorisé dans la correction.**

## Énoncé

Écris une fonction qui résout un ordre d'installation de paquets à partir de leurs dépendances ( tri topologique ). Un paquet ne peut être installé qu'après toutes ses dépendances. À chaque étape, on installe les paquets prêts par ordre alphabétique .

## Signature imposée

```python
def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
```

## Contraintes

- Entrée vide → retourner [] .
- Les paquets sans dépendance sortent en premier.
- Dépendances circulaires → retourner [] .
- Auto-dépendance → retourner [] .
- Une dépendance vers un paquet inexistant est ignorée.

## Exemples (entrée → résultat attendu)

```python
package_dependency_resolver({"app":["database"], "database":["driver"], "driver":[]})  # → ['driver', 'database', 'app']
```

```python
package_dependency_resolver({"A":[], "B":["A"], "C":["A","B"]})  # → ['A', 'B', 'C']
```

```python
package_dependency_resolver({})  # → []
```

```python
package_dependency_resolver({"X":["Y"], "Y":["X"]})  # → []
```

```python
package_dependency_resolver({"web":[], "api":[], "frontend":["web"], "backend":["api"]})  # → ['api', 'web', 'backend', 'frontend']
```

```python
package_dependency_resolver({"A":["B"], "B":["C"], "C":["A"]})  # → []
```

## Correction expliquée

On retire à chaque tour tous les paquets sans dépendance restante, triés alphabétiquement, puis on met à jour les dépendances.

**Complexité :** Implémentation simple par balayages successifs ; adaptée aux tailles de l'exercice.

**Point de vigilance :** Une dépendance inconnue est ignorée ; si aucun paquet n'est disponible et qu'il en reste, il existe un cycle.

[Voir la solution Python](py_package_dependency_resolver.py) · [Retour à l'index](../../README.md)

Source de l'énoncé : [Gitbook-03, Exam Rank 04](https://thorfinn61.github.io/Gitbook-03/#package_dependency_resolver). Description rédigée/adaptée pour ce dépôt.
