class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dt = {}
        for s in strs:
            count = [0] * 26
            for char in s:
                count[ord(char) - ord('a')] += 1
            count = tuple(count)
            if count not in dt:
                dt[count] = []
            dt[count].append(s)
        
        res = []
        for count in dt:
            res.append(dt[count])
        return res