from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == n and j == m:
                return diff == 0

            # Parse numbers from s1
            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True

            # Parse numbers from s2
            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True

            # Consume wildcard characters from the opposite side
            if diff > 0:
                if j < m and s2[j].isalpha():
                    if dfs(i, j + 1, diff - 1):
                        return True

            elif diff < 0:
                if i < n and s1[i].isalpha():
                    if dfs(i + 1, j, diff + 1):
                        return True

            else:
                if i < n and j < m:
                    if s1[i].isalpha() and s2[j].isalpha():
                        if s1[i] == s2[j]:
                            if dfs(i + 1, j + 1, 0):
                                return True

            return False

        return dfs(0, 0, 0)