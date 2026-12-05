class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        curr, out = [], []
        nums.sort()
        def helper(nums):
            if not nums:
                out.append(curr.copy())
                return
            for i in range(len(nums)):
                if i+1 < len(nums) and nums[i+1] == nums[i]:
                    continue
                curr.append(nums[i])
                helper(nums[:i] + nums[i+1:])
                curr.pop()
        helper(nums)
        return out
                
                
        