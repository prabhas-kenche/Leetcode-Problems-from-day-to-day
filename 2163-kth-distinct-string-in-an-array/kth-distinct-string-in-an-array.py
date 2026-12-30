class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        h = {}

        for i in arr:
            if i in h.keys():
                h[i] += 1
            else:
                h[i] = 1

        c = k
        for i in h.keys():
            if h[i] == 1:
                c = c - 1
                if c == 0:
                    return i

        return ""