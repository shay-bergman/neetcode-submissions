class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {')': '(',
                    ']': '[',
                    '}': '{',}
        stack = []
        for c in s:
            if c in brackets and stack and brackets[c] == stack[-1]:
                stack.pop()
            else:
                stack.append(c)
        return not len(stack)
        