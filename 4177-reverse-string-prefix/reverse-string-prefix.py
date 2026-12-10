class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        l = []

        for i in s:
            l.append(i)

        i = 0
        j = k - 1

        while(i < j):
            l[i], l[j] = l[j], l[i]
            i += 1
            j -= 1

        return "".join(l)