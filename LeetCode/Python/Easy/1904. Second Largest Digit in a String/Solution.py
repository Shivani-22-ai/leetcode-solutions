class Solution:
    def secondHighest(self, s: str) -> int:
        fir = -1
        sec = -1
        for i in s:
            if i.isdigit():
                if int(i) > fir:
                    sec = fir
                    fir = int(i)
                    continue
                if int(i) > sec:
                    sec = int(i)
        if fir == sec:
            return -1
        return sec

            



        