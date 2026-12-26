class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        mn = min(nums)
        mx = max(nums)
        lst = []
        for i in range(mn,mx):
            if i not in nums:
                lst.append(i)
        return lst