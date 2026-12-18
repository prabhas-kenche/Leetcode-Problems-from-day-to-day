class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        d = {}

        for i in nums:
            if i in d.keys():
                d[i] += 1
            else:
                d[i] = 1

        for key, value in d.items():
            if(key % 2 == 0 and value == 1):
                return key

        return -1
