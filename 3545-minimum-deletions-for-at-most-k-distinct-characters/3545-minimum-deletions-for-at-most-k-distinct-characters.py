from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())

        return sum(freq[:max(0, len(freq) - k)])