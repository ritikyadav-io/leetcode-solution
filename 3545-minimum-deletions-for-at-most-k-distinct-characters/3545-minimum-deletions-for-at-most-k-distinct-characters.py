from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        to_remove = len(freqs) - k
        if to_remove <= 0:
            return 0
        return sum(freqs[:to_remove])
