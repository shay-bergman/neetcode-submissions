class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for ast in asteroids:
            explode = False
            while stack and stack[-1] > 0 and ast < 0 and not explode:
                if stack[-1] == -ast:
                    stack.pop()
                    explode = True
                elif stack[-1] > abs(ast):
                    explode = True
                else:
                    stack.pop() 
            if not explode:
                stack.append(ast)    
        return stack
                    
        