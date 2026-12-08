class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        prefix = 0
        min_diff = float('inf')
        ans = 0
        n = len(nums)

        for i, num in enumerate(nums):
            prefix += num

            left_avg = prefix // (i + 1)
            right_avg = (total - prefix) // (n - i - 1) if i < n - 1 else 0

            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                ans = i

        return ans