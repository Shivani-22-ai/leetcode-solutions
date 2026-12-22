from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hm = Counter(s)
        if len(hm) <= k:
            return 0
        else:
            return min(hm.values())

        