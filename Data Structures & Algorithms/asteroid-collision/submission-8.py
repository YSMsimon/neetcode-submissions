class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for ast in asteroids:
            ast_explode = False
            while not ast_explode and stack and stack[-1] > 0 and ast < 0:
                if stack[-1] < - ast:
                    stack.pop()
                elif stack[-1] > -ast:
                    ast_explode = True
                else:
                    stack.pop()
                    ast_explode = True
            if ast_explode == False:
                stack.append(ast)
            

        return stack