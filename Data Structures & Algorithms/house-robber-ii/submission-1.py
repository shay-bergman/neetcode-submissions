class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
                return nums[0]

        def helper(nums):
            if len(nums) == 1:
                return nums[0]
            dp = [max(nums[-1], nums[-2]), nums[-1]]
            # start from the third house from the end, and go backwards
            for i in range(len(nums)-3, -1, -1):
                temp = max(nums[i] + dp[1], dp[0])
                dp[1] = dp[0]
                dp[0] = temp
            return dp[0]
            
        return max(helper(nums[1:]), helper(nums[:-1]))

        