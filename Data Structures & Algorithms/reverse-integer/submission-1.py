class Solution:
    def reverse(self, x: int) -> int:
        neg = x < 0
        x = abs(x)
        res = 0
        while x:
            res *= 10
            curr_dig = x % 10
            x //= 10
            res += curr_dig 
        
        if res > 2**31 - 1:
            return 0
        if neg:
            return -1 * res
        return res
