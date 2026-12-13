class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        
        def helper(i, target):
            if target == 0:
                return True
            if target < 0 or i >= len(nums):
                return False

            return (helper(i + 1, target - nums[i]) or
                    helper(i + 1, target))
        
        return helper(0, total//2)
            
            