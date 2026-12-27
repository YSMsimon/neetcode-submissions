class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in {'+', '-', '*', '/'}:
                stack.append(token)
            else:
                val2 = stack.pop()
                val1 = stack.pop()
                if token == '+':
                    stack.append(str(int(val1) + int(val2)))
                elif token == '-':
                    stack.append(str(int(val1) - int(val2)))
                elif token == '*':
                    stack.append(str(int(val1) * int(val2)))
                elif token == '/':
                    stack.append(str(int(int(val1) / int(val2))))
        return int(stack[-1])
