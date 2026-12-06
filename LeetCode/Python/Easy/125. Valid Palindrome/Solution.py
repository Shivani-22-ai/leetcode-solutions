class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        i = 0
        j = len(s)-1
        while(i<j):
            if s[i].isalnum() and s[j].isalnum() and s[i] != s[j]:
                return False
            if s[i].isalnum() and s[j].isalnum() and s[i] == s[j]:
                i+=1
                j-=1
            elif s[i].isalnum():
                j-=1
            else:
                i+=1
        return True
