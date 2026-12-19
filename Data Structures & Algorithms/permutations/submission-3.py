class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        out, curr = [], []
        def helper(nums):
            if not len(nums):
                out.append(curr.copy())
                return
            for j in range(len(nums)):
                curr.append(nums[j])
                helper(nums[:j] + nums[j+1:])
                curr.pop()
        helper(nums)
        return out
        
