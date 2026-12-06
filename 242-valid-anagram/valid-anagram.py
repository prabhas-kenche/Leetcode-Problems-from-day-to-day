class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        if(len(t) > len(s)):
            for i in t:
                if i in d.keys():
                    d[i] += 1
                else:
                    d[i] = 1

            for i in s:
                if i in d.keys():
                    d[i] -= 1

            for key, value in d.items():
                if value > 0:
                    return False
        
        else:
            for i in s:
                if i in d.keys():
                    d[i] += 1
                else:
                    d[i] = 1

            for i in t:
                if i in d.keys():
                    d[i] -= 1

            for key, value in d.items():
                if value > 0:
                    return False

        return True