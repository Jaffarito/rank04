def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    """Fusionne les listes en préservant les doublons et l'ordre croissant."""
    values = []
    for sublist in lists:
        values.extend(sublist)
    return sorted(values)
