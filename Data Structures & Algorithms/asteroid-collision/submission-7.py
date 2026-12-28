class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        '''
        [4, 5, -9]

        [-9]

        [-9, -3, 5, -3]

        [-9, -3, 5]

        '''
        stack = []

        for ast in asteroids:
            while stack and stack[-1] > 0 and ast < 0:
                if stack[-1] < -ast:
                    stack.pop()
                elif stack[-1] == -ast:
                    stack.pop()
                    ast = 0
                else:
                    ast = 0
            if ast != 0:
                stack.append(ast)
            
        return stack