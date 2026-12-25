class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix = ''

        i = 0
        j = 1

        while i < len(strs[0]):
            char = strs[0][i]
            j = 1
            while j < len(strs):
                if i >= len(strs[j]) or strs[j][i] != char:
                    return prefix
                j += 1
            prefix += char
            i += 1

        return prefix