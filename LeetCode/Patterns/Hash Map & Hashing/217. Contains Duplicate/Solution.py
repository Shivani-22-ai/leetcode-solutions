class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        i = 0
        j = i+1
        while(j<len(nums)):
            if nums[i] != nums[j]:
                j+=1
                i+=1
            else:
                return True
        return False
