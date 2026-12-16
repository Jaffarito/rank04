def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    """Résout les dépendances par lots alphabétiques ; [] en cas de cycle."""
    remaining = {
        name: [dep for dep in dependencies if dep in packages]
        for name, dependencies in packages.items()
    }
    installed = []

    while remaining:
        # Tous les paquets prêts au début du tour constituent un même lot.
        ready = sorted(name for name, deps in remaining.items() if not deps)
        if not ready:
            return []

        for name in ready:
            installed.append(name)
            del remaining[name]

        for name in remaining:
            remaining[name] = [
                dep for dep in remaining[name] if dep in remaining
            ]

    return installed
