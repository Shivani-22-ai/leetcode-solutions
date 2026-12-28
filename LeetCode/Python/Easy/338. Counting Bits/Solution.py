def checkBit(n):
    c = 0
    while n!= 0:
        c+=1
        n = n & (n-1)
    return c
class Solution:
    def countBits(self, n: int) -> list[int]:
        dp = [0]*(n+1)
        for i in range(1,n+1):
            dp[i] = checkBit(i)
        return dp