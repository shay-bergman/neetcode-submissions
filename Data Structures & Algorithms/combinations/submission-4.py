class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        curr, out = [], []
        def helper(i, k):
            if not k:
                out.append(curr.copy())
                return
            if i > n:
                return
            
            curr.append(i)
            helper(i+1, k-1)
            curr.pop()
            helper(i+1, k)
        
        helper(1, k)
        return out

        