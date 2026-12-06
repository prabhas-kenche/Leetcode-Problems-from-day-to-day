class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_str = ""
        for i in s:
            if(ord(i) >= 65 and ord(i) <= 90):
                new_str += i
            elif(ord(i) >= 97 and ord(i) <= 122):
                new_str += i
            elif(ord(i) >= 48 and ord(i) <= 57):
                new_str += i

        new_str = new_str.lower()
        
        i = 0
        j = len(new_str) - 1

        while(i < j):
            if(new_str[i] == new_str[j]):
                i += 1
                j -= 1
            else:
                return False

        return True