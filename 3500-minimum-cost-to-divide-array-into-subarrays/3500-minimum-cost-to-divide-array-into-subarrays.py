class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        s = [0] * (n + 1)
        c = [0] * (n + 1)

        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                curr = (
                    dp[j]
                    + s[i] * (c[i] - c[j])
                    + k * (c[n] - c[j])
                )
                dp[i] = min(dp[i], curr)

        return dp[n]