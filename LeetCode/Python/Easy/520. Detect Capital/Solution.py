class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        c = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        if word[0] in c:
            for i in range(1,len(word)):
                if word[i] in c and word[i-1] not in c:
                    return False
            return True
        else:
            for i in range(1,len(word)):
                if word[i] in c:
                    return False
            return True

