class Solution:
    def reverseOnlyLetters(self, s: str) -> str:

        l = []
        for i in s:
            l.append(i)

        i = 0
        j = len(s) - 1 

        while(i < j):
            if((ord(l[i]) < 65 or ord(l[i]) > 90) and (ord(l[i]) < 97 or ord(l[i]) > 122)):
                i += 1
            elif((ord(l[j]) < 65 or ord(l[j]) > 90) and (ord(l[j]) < 97 or ord(l[j]) > 122)):
                j -= 1
            else:
                l[i], l[j] = l[j], l[i]
                i += 1
                j -= 1
        
        return "".join(l)