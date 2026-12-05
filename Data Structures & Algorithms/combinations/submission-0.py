class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums = list(range(1, n+1))
        out, curr = [], []
        
        def helper(i):
            if len(curr) == k:
                out.append(curr.copy())
                return
            if i >= n:
                return
            
            curr.append(nums[i])
            helper(i+1)
            curr.pop()
            helper(i+1)
        
        helper(0)
        return out

        