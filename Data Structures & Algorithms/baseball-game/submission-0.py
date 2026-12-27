class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for operation in operations:
            if operation == '+':
                self.add_num(stack)
            elif operation == 'C':
                self.remove_last(stack)
            elif operation == 'D':
                self.multiply(stack)
            else:
                stack.append(operation)
            
        return sum([int(num) for num in stack])

    

    def add_num(self, stack) -> None:
        stack.append(str(int(stack[-1]) + int(stack[-2])))

    def remove_last(self, stack) -> None:
        stack.pop()

    def multiply(self, stack) -> None:
        stack.append(str(int(stack[-1]) * 2))