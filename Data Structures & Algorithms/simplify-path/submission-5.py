class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        lst = path.split('/')
        stack = []
        for item in lst:
            if item == '..':
                if stack:
                    stack.pop()
            elif item != '' and item != '.':
                stack.append(item)

        return '/' + '/'.join(stack)
        
        
