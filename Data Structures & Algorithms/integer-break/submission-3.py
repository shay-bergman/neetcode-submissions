class Solution:
    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n - 1
        dp = [i for i in range(n+1)]
        for i in range(5, n + 1):
            dp[i] = 3 * dp[i - 3]
        return dp[n]