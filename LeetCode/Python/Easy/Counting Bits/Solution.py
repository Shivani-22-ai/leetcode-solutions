def checkBit(i,j):
    return (i>>j & 1)
class Solution:
    def countBits(self, n: int) -> list[int]:
        dp = [0]*(n+1)
        
        for i in range(1,n+1):
            if checkBit(n,i):
                dp[i] = dp[i-1] + 1
            else:
                dp[i] = dp[i-1]
        return dp