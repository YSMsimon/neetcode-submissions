class Solution:
    def decodeString(self, s: str) -> str:
        stack = []      
        digit = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}
        for char in s:
            if char == ']':
                substring = ''
                while stack[-1] != '[':
                    substring = stack[-1] + substring
                    stack.pop()
                stack.pop()
                num = ''
                while stack and stack[-1] in digit:
                    num = stack[-1] + num
                    stack.pop()
                stack.append(int(num) * substring)
            else:
                stack.append(char)

        return ''.join(stack)