class Solution:
    def firstUniqChar(self, s: str) -> int:
        for i,num in enumerate(s):
            if s.count(num) == 1:
                return i
        return -1
        