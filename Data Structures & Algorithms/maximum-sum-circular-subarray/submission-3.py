class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        currMax = currMin = 0
        maxSum = minSum = nums[0]
        for n in nums:
            currMax = max(n, currMax + n)
            currMin = min(n, currMin + n)
            maxSum = max(maxSum, currMax)
            minSum = min(minSum, currMin )
        
        return max(maxSum, sum(nums) - minSum) if minSum != sum(nums) else maxSum