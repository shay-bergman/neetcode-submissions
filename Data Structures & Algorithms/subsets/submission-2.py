class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        out = []
        def helper(i):
            if i == len(nums) - 1:
                out.append([]) 
                out.append([nums[-1]])
                return
            helper(i+1)
            for j in range(len(out)):
                cpy = out[j].copy()
                cpy.append(nums[i])
                out.append(cpy)
        helper(0)
        return out
