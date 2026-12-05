class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        out, curr = [], []
        
        def helper(i):
            if len(curr) == k:
                out.append(curr.copy())
                return
            if i > n:
                return
            
            curr.append(i)
            helper(i+1)
            curr.pop()
            helper(i+1)
        
        helper(1)
        return out

        