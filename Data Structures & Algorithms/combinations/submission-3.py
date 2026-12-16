class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        curr, out = [], []
        nums = list(range(1, n+1))
        def helper(i, k):
            if not k:
                out.append(curr.copy())
                return
            if i >= len(nums):
                return
            
            curr.append(nums[i])
            helper(i+1, k-1)
            curr.pop()
            helper(i+1, k)
        
        helper(0, k)
        return out

        