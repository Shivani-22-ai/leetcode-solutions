class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        i = 0
        j = len(nums)-1
        a = [0]*len(nums)
        k = j
        for k in range(len(nums)-1,-1,-1):
            if abs(nums[i]) > abs(nums[j]):
                a[k] = nums[i]**2
                i+=1
            else:
                a[k] = nums[j]**2
                j-=1
        return a


