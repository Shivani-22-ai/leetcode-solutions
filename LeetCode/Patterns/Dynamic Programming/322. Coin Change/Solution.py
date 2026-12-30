class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [[float('inf')]*(amount+1) for _ in range(len(coins))]
        dp[0][0] = 0
        for j in range(1,amount+1):
            if j % coins[0] == 0:
                dp[0][j] = j//coins[0]
        
        for i in range(1,len(coins)):
            for j in range(amount+1):
                if j - coins[i] >= 0:
                    dp[i][j] = min(dp[i][j-coins[i]]+1,dp[i-1][j])
                else:
                    dp[i][j] = dp[i-1][j]
        if dp[len(coins)-1][amount] == float('inf'):
            return -1
        return dp[len(coins)-1][amount]
