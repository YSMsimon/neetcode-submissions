class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for i in range(len(position)):
            position[i] = position[i], speed[i]
        
        position.sort()

        for i in range(len(position) - 1, -1, -1):

            if stack:
                prev_pos = stack[-1][0]
                prev_speed = stack[-1][1]
                if ((target - prev_pos) / prev_speed) < ((target - position[i][0]) / position[i][1]):
                    stack.append((position[i][0], position[i][1]))
            else:
                stack.append((position[i][0], position[i][1]))


        return len(stack)