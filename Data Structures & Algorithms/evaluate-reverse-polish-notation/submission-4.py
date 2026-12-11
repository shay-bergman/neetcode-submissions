class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ['+', '-', '*', '/']
        stack = []
        for t in tokens:
            if t in operators:
                b, a = stack.pop(), stack.pop()
                if t == '+':
                    t = a + b
                elif t == '-':
                    t = a - b
                elif t == '*':
                    t = a * b
                else:
                    t = a / b
            stack.append(int(t))

        return stack[-1]