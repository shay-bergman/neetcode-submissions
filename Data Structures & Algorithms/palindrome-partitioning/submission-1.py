class Solution:
    def partition(self, s: str) -> List[List[str]]:
        curr, out = [], []

        def helper(i):
            if i >= len(s):
                out.append(curr.copy())
                return
            for j in range(i, len(s)):
                sub = s[i:j+1]
                if self.isPali(sub):
                    curr.append(sub)
                    helper(j+1)
                    curr.pop()
        
        helper(0)
        return out
    
    def isPali(self, s):
        return s == s[::-1]
        