class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        st = ''
        for j in range(len(strs[0])):
            char = strs[0][j]
            for i in range(1, len(strs)):
                if j >= len(strs[i]) or strs[i][j] != char:
                    return st
            
            st += char
        return st
        
        