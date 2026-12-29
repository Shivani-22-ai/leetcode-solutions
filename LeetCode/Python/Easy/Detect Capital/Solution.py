class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        c = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        s = "abcdefghijklmnopqrstuvwxyz"
        f = 0
        if word[0] in c:
            for i in range(1,len(word)):
                if word[i] in 

