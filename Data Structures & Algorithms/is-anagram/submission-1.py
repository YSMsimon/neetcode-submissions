class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_map1 = {}
        hash_map2 = {}

        for st in s:
            hash_map1[st] = hash_map1.get(st, 0) + 1
        for st in t:
            hash_map2[st] = hash_map2.get(st, 0) + 1
        if hash_map1 == hash_map2:
            return True
        return False