class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}

        for i in range(len(nums)):
            d[nums[i]] = i

        for old, new in operations:
            idx = d[old]

            nums[idx] = new

            d[new] = idx
            del d[old]

        return nums

