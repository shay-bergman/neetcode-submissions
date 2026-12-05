class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        comb = []

        def helper(i, target):
            if target == 0:
                res.append(comb.copy())
                return
            elif target < 0 or i >= len(nums):
                return
            
            comb.append(nums[i])
            helper(i, target - nums[i])

            comb.pop()
            helper(i+1, target)

        helper(0, target)
        return res
