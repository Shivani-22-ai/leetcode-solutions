class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        mx = float('-inf')
        for i in range(len(accounts)):
            mx = max(mx,sum(accounts[i]))
        return mx
        