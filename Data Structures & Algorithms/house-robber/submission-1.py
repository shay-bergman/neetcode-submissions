class Solution:
    def rob(self, nums: List[int]) -> int:
        
        n = len(nums)
        if n < 2:
            return nums[0]

        dp = [nums[-1], max(nums[-1], nums[-2])]
        curr = 0
        for i in range(n-3, -1, -1):
            dp[curr] = max(dp[curr] + nums[i], dp[1-curr])
            curr = 1 - curr
        if n % 2:
            return dp[0]
        return dp[1]