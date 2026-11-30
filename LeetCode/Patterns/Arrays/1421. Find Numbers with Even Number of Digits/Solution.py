class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        #BRUTE FORCE
        c=0
        for i in range(len(nums)):
            if (10<=nums[i]<=99) or (1000<=nums[i]<=9999) or (100000<=nums[i]<=999999):
                c+=1
        return c

        #OPTIMAL 
        c=0
        for i in range(len(nums)):
            s = str(nums[i])
            if len(s)%2==0:
                c+=1
        return c



        