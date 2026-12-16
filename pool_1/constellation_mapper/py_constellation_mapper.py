def constellation_mapper(stars: list[tuple[int, int]], size: int) -> list[str]:
    """Construit une grille de caractères avec les étoiles (ligne, colonne)."""
    if size <= 0:
        return []

    positions = set(stars)
    sky = []
    for y in range(size):
        row = ""
        for x in range(size):
            row += "*" if (y, x) in positions else "."
        sky.append(row)
    return sky
