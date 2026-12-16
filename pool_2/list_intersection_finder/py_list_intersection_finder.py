def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    """Éléments communs, dans l'ordre de la première liste, sans doublons."""
    if not lists:
        return []

    # Exception explicitement demandée dans l'énoncé source.
    if len(lists) == 1:
        return lists[0][:]

    result = []
    for value in lists[0]:
        if value not in result and all(value in other for other in lists[1:]):
            result.append(value)
    return result
