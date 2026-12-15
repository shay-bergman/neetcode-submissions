class Solution:
    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n - 1
        r = n % 3
        if r == 0:
            return 3 ** (n // 3)
        if r == 1:                     
            return 3 ** ((n - 4) // 3) * 4
        return 3 ** ((n - 2) // 3) * 2