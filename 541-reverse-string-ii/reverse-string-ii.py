class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        chars = list(s)

        start = 0

        while start < len(chars):
            i = start
            j = min(start + k - 1, len(chars) - 1)

            while i < j:
                chars[i], chars[j] = chars[j], chars[i]
                i += 1
                j -= 1

            start += 2 * k

        return "".join(chars)