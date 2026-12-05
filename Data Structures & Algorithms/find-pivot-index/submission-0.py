class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix, postfix = [], []
        preTotal = postTotal = 0
        R = len(nums) - 1
        for L in range(len(nums)):
            preTotal += nums[L]
            prefix.append(preTotal)
            postTotal += nums[R]
            postfix.append(postTotal)
            R -= 1
        postfix = postfix[::-1]

        for i in range(len(nums)):
            if postfix[i] == prefix[i]:
                return i
        return -1
            
        