class Solution:
    def replaceDigits(self, s: str) -> str:
        
        def shift(ch,i):
            return chr(ord(ch)+int(i))
        res = s[0]
        for i in range(1,len(s)):
            if i%2 != 0:
                res += shift(s[i-1],s[i])
            else:
                res += s[i]
        return res
