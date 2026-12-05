class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        maxSum = minSum = nums[0]
        currMax = currMin = total = 0

        for n in nums:
            total += n
            currMax = max(currMax + n, n)
            maxSum = max(maxSum, currMax)
            currMin = min(currMin + n, n)
            minSum = min(minSum, currMin)
        
        return maxSum if maxSum < 0 else max(maxSum, total - minSum)