class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        point = 0
        newst = ""
        while point < len(word1) or point < len(word2):
            if point < len(word1):
                newst += word1[point]
            if point < len(word2):
                newst += word2[point]
            point += 1
        return newst