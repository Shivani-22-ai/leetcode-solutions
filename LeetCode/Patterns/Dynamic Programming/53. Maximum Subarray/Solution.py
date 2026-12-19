class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        s = nums[0]
        ma = nums[0]
        for i in range(1,len(nums)):
            s = max(nums[i], s+nums[i])
            ma = max(ma,s)
        return ma
        