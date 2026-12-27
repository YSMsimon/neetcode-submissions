class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mp = {'(': ')', '[': ']', '{': '}'}
        for char in s:
            if char in mp:
                stack.append(char)
            else:
                if not stack or mp[stack.pop()] != char:
                    return False
        if len(stack) == 0:
            return True
        else:
            return False
        