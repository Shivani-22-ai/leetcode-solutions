class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curr = 0
        ans = 0
        mp = {0:1}
        for i in nums:
            curr += i
            if curr - k in mp:
                ans += mp[curr-k]
            mp[curr] = mp.get(curr,0)+1
        return ans
        