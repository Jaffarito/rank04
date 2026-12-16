def array_rotation_detector(arr1: list[int], arr2: list[int]) -> bool:
    """Vérifie si arr2 est une rotation circulaire de arr1."""
    if len(arr1) != len(arr2):
        return False

    n = len(arr1)
    if n == 0:
        return True

    # Essayer chaque décalage évite les erreurs en présence de doublons.
    for shift in range(n):
        if all(arr1[(i + shift) % n] == arr2[i] for i in range(n)):
            return True
    return False
