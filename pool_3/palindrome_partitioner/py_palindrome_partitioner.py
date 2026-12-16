def palindrome_partitioner(s: str) -> int:
    """Renvoie le nombre minimal de coupes en sous-chaînes palindromes."""
    if not s:
        return 0

    # cuts[end] : nombre minimum de coupes pour s[:end + 1].
    cuts = list(range(len(s)))
    for end in range(len(s)):
        for start in range(end + 1):
            segment = s[start:end + 1]
            if segment == segment[::-1]:
                candidate = 0 if start == 0 else cuts[start - 1] + 1
                cuts[end] = min(cuts[end], candidate)

    return cuts[-1]
