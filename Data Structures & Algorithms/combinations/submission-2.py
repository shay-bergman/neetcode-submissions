class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        out, curr = [], []

        def helper(i):
            if len(curr) == k:
                out.append(curr.copy())
                return
            if i > n:
                return
            
            for j in range(i, n+1):
                curr.append(j)
                helper(j+1)
                curr.pop()
        
        helper(1)
        return out
