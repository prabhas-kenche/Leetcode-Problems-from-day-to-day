class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        h = {}

        for c in s:
            if c in h.keys():
                h[c] += 1
            else:
                h[c] = 1

        for c in t:
            if c not in h.keys():
                return False
            if h[c] == 0:
                return False
            h[c] -= 1

            
        return True