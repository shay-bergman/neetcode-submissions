class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for ast in asteroids:
            alive = True
            while alive and stack and stack[-1] > 0 and ast < 0:
                top = stack[-1]
                if top <= -ast: stack.pop()
                alive = top < -ast
            if alive: stack.append(ast)    
        return stack