class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        i = 0
        j = len(nums)-1
        k = len(nums)-1
        a = [0]*len(nums)
        while(i<=j):
            if abs(nums[i]) <= abs(nums[j]):
                a[k] = nums[j]**2
                k-=1
                j-=1
            else:
                a[k] = nums[i]**2
                i+=1
                k-=1
        return a
