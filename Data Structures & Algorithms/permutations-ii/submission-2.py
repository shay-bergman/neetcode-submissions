class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        curr, out = [], []
        nums.sort()
        def helper(nums):
            if not nums:
                out.append(curr.copy())
                return
            i = 0
            while i < len(nums):
                while i+1 < len(nums) and nums[i+1] == nums[i]:
                    i += 1
            
                curr.append(nums[i])
                helper(nums[:i] + nums[i+1:])
                curr.pop()

                i += 1

        helper(nums)
        return out