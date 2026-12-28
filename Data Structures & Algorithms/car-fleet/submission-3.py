class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        for i in range(len(position)):
            position[i] = position[i], speed[i]
        position.sort()

        stack = []
        for i in range(len(position) -1, -1, -1):
            if not stack or ((target - stack[-1][0]) / stack[-1][1]) \
            < ((target - position[i][0]) / position[i][1]):
                stack.append((position[i][0], position[i][1]))

        
        return len(stack)