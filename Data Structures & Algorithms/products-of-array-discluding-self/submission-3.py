class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        post, pre, output = [1], [1], []
        R = len(nums) - 2
        for L in range(1, len(nums)):
            pre.append(pre[-1] * nums[L-1])
            post.append(post[-1] * nums[R+1])
            R -= 1

        for i in range(len(nums)):
            output.append(pre[i] * post[len(nums) - 1 - i])
        
        return output
        