def reverse(x):
    rev = 0
    while x != 0:
        rev = rev * 10 + x % 10
        x = x // 10
    return rev

class Solution:
    def reverse(self, x: int) -> int:
        num = reverse(abs(x))

        if num > 2**31 - 1:
            return 0

        if x < 0:
            num = -num

        if num < -2**31:
            return 0

        return num
        
        