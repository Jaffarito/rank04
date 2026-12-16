def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    """Maximum de chaque fenêtre contiguë de taille k."""
    if not nums or k <= 0 or k > len(nums):
        return []

    result = []
    for start in range(len(nums) - k + 1):
        result.append(max(nums[start:start + k]))
    return result
