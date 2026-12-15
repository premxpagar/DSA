class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            dp = [0] * (n + 2)
            ans = 0

            for row in g:
                new = [0] * (n + 2)

                for j in range(1, n + 1):
                    if row[j - 1] == 1:
                        new[j] = 1 + min(dp[j - 1], dp[j], dp[j + 1])
                        ans += new[j] - 1

                dp = new

            return ans

        return count(grid[::-1]) + count(grid)