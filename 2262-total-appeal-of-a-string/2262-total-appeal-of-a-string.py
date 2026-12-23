class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        total = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            total += i - last[idx]
            ans += total
            last[idx] = i

        return ans