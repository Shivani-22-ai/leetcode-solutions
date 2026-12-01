from collections import Counter
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        s1 = Counter(s)
        s2 = Counter(t)
        for i in s2:
            if i not in s1:
                return i
            if s2[i] > s1[i]:
                return i
        
        