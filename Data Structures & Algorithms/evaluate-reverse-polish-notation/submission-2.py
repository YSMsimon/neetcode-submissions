class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == '+':
                val2 = int(stack[-1])
                stack.pop()
                val1 = int(stack[-1])
                stack.pop()
                stack.append(str(val1 + val2))
            elif token == '-':
                val2 = int(stack[-1])
                stack.pop()
                val1 = int(stack[-1])
                stack.pop()
                stack.append(str(val1 - val2))
            elif token == '*':
                val2 = int(stack[-1])
                stack.pop()
                val1 = int(stack[-1])
                stack.pop()
                stack.append(str(val1 * val2))
            elif token == '/':
                val2 = int(stack[-1])
                stack.pop()
                val1 = int(stack[-1])
                stack.pop()
                stack.append(str(int(val1 / val2)))
            else:
                stack.append(token)
        
        return int(stack[-1])