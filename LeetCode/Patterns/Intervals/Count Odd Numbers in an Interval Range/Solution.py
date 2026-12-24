class Solution:
    def countOdds(self, low: int, high: int) -> int:
        c = 0
        s = 0
        if low%2 == 1:
            c += 1
            s = low+2
        else:
            s = low+1
        while s<=high:
            c+=1
            s+=2
        return c
        