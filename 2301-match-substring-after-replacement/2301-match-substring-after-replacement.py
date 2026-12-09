from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)

        n, m = len(s), len(sub)
        for start in range(n - m + 1):
            if all(
                s[start + j] == sub[j] or s[start + j] in allowed[sub[j]]
                for j in range(m)
            ):
                return True

        return False
