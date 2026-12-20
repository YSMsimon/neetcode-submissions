class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dt = {}
        
        for word in strs:
            mapping = [0] * 26
            for char in word:
                mapping[ord(char) - ord('a')] += 1
            mapping = tuple(mapping)
            if mapping not in dt:
                dt[mapping] = []
            dt[mapping].append(word)

        lst = []
        for terms in dt:
            lst.append(dt[terms])
        return lst
