class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        
        for char in s:
            if char == ']':
                substring = ''
                while stack and stack[-1] != '[':
                    substring = stack[-1] + substring
                    stack.pop()
                stack.pop()
                num = ''
                while stack and stack[-1].isdigit():
                    num = stack[-1] + num
                    stack.pop()
                num = int(num)
                stack.append(substring * num)
            else:
                stack.append(char)

        return ''.join(stack)