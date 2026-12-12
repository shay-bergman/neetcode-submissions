class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxPro = nums[0]
        currMax = currMin = 1
        for n in nums:
            temp = max(n, currMax * n, currMin * n)
            currMin = min(n, currMax * n, currMin * n)
            currMax = temp
            maxPro = max(maxPro, currMax)
        return maxPro

        

        
        