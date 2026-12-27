class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLen = float('inf') 
        L = curr = 0
        for R in range(len(nums)):
            curr += nums[R]
            while L <= R and curr >= target:
                minLen = min(minLen, R - L + 1)
                curr -= nums[L]
                L += 1
        return minLen if minLen < float('inf') else 0