class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = []

        for i in s:
            chars.append(i)

        for i in range(len(chars)):
            if(chars[i].isdigit()):
                c = ord(chars[i-1]) + int(chars[i])
                c = chr(c)
                chars[i] = c

        return "".join(chars)