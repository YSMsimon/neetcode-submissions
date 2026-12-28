class Solution:
    def decodeString(self, s: str) -> str:
        '''
        2[a3[b]]c
        2[abbb]c
        abbbabbbc


        2[a3[b]]c

        st = 
        num = 

        axb3[z]4[c]
        axbzzzcccc
        '''
        stack = []
        digit = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}
        for char in s:
            if char != ']':
                stack.append(char)
            else:
                st = ''
                while stack[-1] != '[':
                    st = stack[-1] + st
                    stack.pop()
                stack.pop()
                num = ''
                while stack and stack[-1] in digit:
                    num =  stack[-1] + num
                    stack.pop()
                stack.append(int(num) * st)
        return ''.join(stack)
    

