class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
        n = len(nums)
        dp = [float('inf')] * n
        for i in range(len(nums)-2, -1, -1):
            if i + nums[i] >= n-1:
                dp[i] = 1
            else:
                dp[i] = 1 + min(dp[i: i+nums[i]+1])
        return dp[0]
        