class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        index = 0
        st = ''
        while index < max(len(word1), len(word2)):
            if index < len(word1):
                st += word1[index]
            if index < len(word2):
                st += word2[index]
            index += 1
        return st

