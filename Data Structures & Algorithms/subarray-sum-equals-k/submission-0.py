class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res, count, prefix = 0, {0 : 1}, 0
        for i in range(len(nums)):
            prefix += nums[i]
            if (prefix - k) in count:
                res += count[prefix - k]
            count[prefix] = 1 + count.get(prefix, 0)
        return res
        

