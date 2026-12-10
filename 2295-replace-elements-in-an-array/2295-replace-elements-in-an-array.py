class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            i = pos.pop(old)
            nums[i] = new
            pos[new] = i

        return nums