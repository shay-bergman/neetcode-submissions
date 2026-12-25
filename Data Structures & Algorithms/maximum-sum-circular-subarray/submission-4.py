class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        currMax = currMin = total = 0
        maxSum = minSum = nums[0]
        for n in nums:
            total += n
            currMax = max(n, currMax + n)
            currMin = min(n, currMin + n)
            maxSum = max(maxSum, currMax)
            minSum = min(minSum, currMin )
        
        return max(maxSum, total - minSum) if minSum != total else maxSum