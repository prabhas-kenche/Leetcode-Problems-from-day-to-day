class Solution:
    def removeAnagrams(self, words: list[str]) -> list[str]:
        ans = []

        for s in words:
            count1 = [0] * 26

            for c in s:
                count1[ord(c) - ord("a")] += 1
            
            if not ans:
                ans.append(s)
                continue

            count2 = [0] * 26

            for c in ans[-1]:
                count2[ord(c) - ord("a")] += 1

            if count1 != count2:
                ans.append(s)

        return ans

            

