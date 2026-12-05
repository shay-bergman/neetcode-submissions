class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        out, curr = [], []

        def helper(i, currSum):
            if currSum == target:
                out.append(curr.copy())
                return
            if i >= len(nums) or currSum > target:
                return
            
            currSum += nums[i]
            curr.append(nums[i])
            helper(i, currSum)
            currSum -= nums[i]
            curr.pop()
            helper(i+1, currSum)
        
        helper(0, 0)
        return out