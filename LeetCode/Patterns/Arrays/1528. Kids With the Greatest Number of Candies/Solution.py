class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]: 
        mx = max(candies)
        lst = [False]*(len(candies))
        for i in range(len(candies)):
            if candies[i]+extraCandies >= mx:
                lst[i] = True
        return lst



        