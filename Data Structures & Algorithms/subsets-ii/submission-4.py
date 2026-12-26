class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        curr, out = [], []
        nums.sort()
        
        def helper(i):
            if i >= len(nums):
                out.append(curr.copy())
                return
            
            curr.append(nums[i])
            helper(i+1)
            curr.pop()
            
            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            helper(i+1)
        
        helper(0)
        return out