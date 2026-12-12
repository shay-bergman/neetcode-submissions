class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        out = []
        def helper(i, j, curr):
            if not (i or j):
                out.append(curr)
                return
            if i:
                curr += '('
                helper(i - 1, j, curr)
                curr = curr[:-1]
            if i < j:
                curr += ')'
                helper(i, j - 1, curr)
                curr = curr[:-1]
        
        helper(n, n, '')
        return out