class Solution:
    def partition(self, s: str) -> List[List[str]]:
        curr, out = [], []
        cache = {}

        def helper(i):
            if i >= len(s):
                out.append(curr.copy())
                return
            for j in range(i, len(s)):
                if self.isPali(i, j, s, cache):
                    curr.append(s[i:j+1])
                    helper(j+1)
                    curr.pop()
        
        helper(0)
        return out
    
    def isPali(self, L, R, s, cache):
        orig_L, orig_R = L, R
        while L < R:
            if (L, R) in cache:
                cache[(orig_L, orig_R)] = cache[(L, R)]
                return cache[(L, R)]
            if s[L] != s[R]:
                cache[(orig_L, orig_R)] = False
                return False
            L += 1
            R -= 1
        cache[(orig_L, orig_R)] = True
        return True