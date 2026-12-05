class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        out = []
        pre = [None]*len(nums)
        suf = pre.copy()
        pre[0] = suf[-1] = 1
        for i in range(1,len(nums)):
            pre[i] = pre[i-1] * nums[i-1]
            suf[-1-i] = suf[-i] * nums[-i]
        for i in range(len(nums)):
            out.append(suf[i] * pre[i])
        return out
