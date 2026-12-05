class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        f1 = 1
        f2 = 2
        for i in range(n-2):
            sum = (f1 + f2)
            f1 = f2
            f2 = sum 

        return sum