class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dt = {}

        for word in strs:
            mp = [0] * 26
            for char in word:
                mp[ord(char) - ord('a')] += 1
            mp = tuple(mp)
            if mp in dt:
                dt[mp].append(word)
            else:
                dt[mp] = [word]
        
        return [dt[x] for x in dt]
