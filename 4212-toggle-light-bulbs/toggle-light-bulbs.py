class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        h = {}

        for i in bulbs:
            if i in h.keys() and h[i] > 0:
                h[i] -= 1
            else:
                h[i] = 1

        a = []

        for i in h.keys():
            if h[i] > 0:
                a.append(i)

        a = sorted(a)

        return a

        