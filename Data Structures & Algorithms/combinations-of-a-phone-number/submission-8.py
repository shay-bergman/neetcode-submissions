class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        out = []
        map = {
            '2': 'abc', '3': 'def',
            '4': 'ghi', '5': 'jkl', '6': 'mno', 
            '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}

        def helper(i, curr):
            if i >= len(digits):
                out.append(curr)
                return
            for c in map[digits[i]]:
                helper(i+1, curr + c)
        
        helper(0, '')
        return out