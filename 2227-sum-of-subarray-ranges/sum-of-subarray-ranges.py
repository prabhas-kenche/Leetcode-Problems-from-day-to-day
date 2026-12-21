class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        add = 0

        for i in range(len(nums)):
            small = nums[i]
            large = nums[i]

            for j in range(i, len(nums)):
                if(nums[j] > large):
                    large = nums[j]
                if(nums[j] < small):
                    small = nums[j]
        
                diff = large - small
                add = add + diff
        return add