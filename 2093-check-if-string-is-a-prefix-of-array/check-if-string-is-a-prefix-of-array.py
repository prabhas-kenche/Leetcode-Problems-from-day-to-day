class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""

        for i in words:
            prefix = prefix + i
            if(prefix == s):
                return True

        return False