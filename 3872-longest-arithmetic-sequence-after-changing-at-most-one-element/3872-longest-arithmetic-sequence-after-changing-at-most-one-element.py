class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        d = [0] * n

        for i in range(1, n):
            d[i] = nums[i] - nums[i - 1]

        left = [2] * n
        right = [2] * n
        left[0] = 1
        right[n - 1] = 1

        for i in range(2, n):
            if d[i] == d[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if d[i + 1] == d[i + 2]:
                right[i] = right[i + 1] + 1

        ans = 3

        for i in range(n):
            ans = max(ans, left[i], right[i])

            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]

                if diff % 2 == 0:
                    diff //= 2
                    length = 3

                    if i > 1 and diff == d[i - 1]:
                        length += left[i - 1] - 1

                    if i < n - 2 and diff == d[i + 2]:
                        length += right[i + 1] - 1

                    ans = max(ans, length)

        return ans