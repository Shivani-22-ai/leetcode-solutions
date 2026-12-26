from collections import Counter
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s = Counter(bulbs)
        lst = []
        for i in s:
            if s[i]%2 == 1:
                lst.append(i)
        if lst:
            lst.sort()
        return lst
