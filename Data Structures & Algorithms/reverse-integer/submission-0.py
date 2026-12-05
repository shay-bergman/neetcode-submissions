class Solution:
    def reverse(self, x: int) -> int:

        is_neg = x < 0
        res = int(str(abs(x))[::-1])
        if res > 2**31 - 1:
            return 0
        if is_neg:
            return res * -1  
        return res 
        