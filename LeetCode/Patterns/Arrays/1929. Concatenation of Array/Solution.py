class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans = [0]*(2*len(nums))
        for i in range(len(nums)):
            ans[i] = nums[i]
            ans[len(nums)+i] = nums[i]
        return ans
        