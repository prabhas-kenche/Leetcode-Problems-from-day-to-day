class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if(len(pattern) != len(words)):
            return False

        ctow = {}
        wtoc = {}

        for i in range(0, len(pattern)):
            ch = pattern[i]
            word = words[i]

            if ch in ctow:
                if ctow[ch] != word:
                    return False

            if word in wtoc:
                if wtoc[word] != ch:
                    return False

            ctow[ch] = word
            wtoc[word] = ch

        return True
