class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        nums.sort()
        n1 = nums[n-1]
        n2 = nums[n-2]
        res = (n1-1)*(n2-1)
        return res
        