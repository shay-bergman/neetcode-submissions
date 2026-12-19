class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        curr, out, seen = [], [], set()
        def helper():
            if len(curr) == len(nums):
                out.append(curr.copy())
                return
            for i in range(len(nums)):
                if i in seen:
                    continue
                seen.add(i)
                curr.append(nums[i])
                helper()
                seen.remove(i)
                curr.pop()
        helper()
        return out
