class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for char in operations:
            if char == '+':
                stack.append(str(int(stack[-2]) + int(stack[-1])))
            elif char == 'D':
                stack.append(str(int(stack[-1]) * 2))
            elif char == 'C':
                stack.pop()
            else:
                stack.append(char)
        summ = 0
        for i in range(len(stack)):
            summ += int(stack[i])
        return summ
    