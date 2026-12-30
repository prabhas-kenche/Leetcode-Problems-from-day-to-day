class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        arr = []

        for i in matrix:
            for v in i:
                arr.append(v)

        arr.sort()

        return arr[k - 1]