class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        pruneSet = set()
        def helper(i, target):
            if target == 0:
                return True
            if target < 0 or i >= len(nums) or (i, target) in pruneSet:
                return False

            if (not (helper(i + 1, target - nums[i]) or
                     helper(i + 1, target))):
                    pruneSet.add((i, target))
                    return False
            else:
                return True
        
        return helper(0, total//2)
            
            