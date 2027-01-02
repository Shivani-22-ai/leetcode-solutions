class Solution:
    def secondHighest(self, s: str) -> int:
        arr = []
        for i in s:
            if i.isdigit():
                arr.append(i)
        s = set(arr)
        if(len(s)==1 or len(s)==0):
            return -1
        m = sorted(s)[-2]
        return int(m)
            



        