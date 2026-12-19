class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minp = float('inf')
        maxprofit = 0
        for i in prices:
            minp = min(minp,i)
            maxprofit = max(maxprofit, i - minp)
        return maxprofit
