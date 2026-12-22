class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre, post = [1] * len(nums), [1] * len(nums)
        for i in range(1, len(nums)):
            pre[i] = nums[i-1] * pre[i-1]
            post[len(nums) - 1 - i] = post[len(nums) - i] * nums[len(nums) - i]
        
        out = []
        for i in range(len(nums)):
            out.append(pre[i] * post[i])
        
        return out

        