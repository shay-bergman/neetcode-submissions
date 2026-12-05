class Solution:
    def isValid(self, s: str) -> bool:
        openers = "([{"
        closers = ")]}"
        stack = []
        for char in s:
            if char in openers:
                stack.append(char)
            else:
                if len(stack) and openers.index(stack[-1]) == closers.index(char):
                    stack.pop()
                else:
                    return False
        return not len(stack)

