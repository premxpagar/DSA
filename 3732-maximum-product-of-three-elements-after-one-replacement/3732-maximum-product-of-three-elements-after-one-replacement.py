class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        k = 10**5

        return max(
            k * nums[-1] * nums[-2],
            k * nums[0] * nums[1],
            -k * nums[-1] * nums[0],
            -k * nums[0] * nums[-1]
        )