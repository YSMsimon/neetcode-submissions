class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s = [0] * 26
        count_t = [0] * 26
        for st in s:
            count_s[ord(st) - ord("a")] += 1
        for st in t:
            count_t[ord(st) - ord("a")] += 1
        if count_s == count_t:
            return True
        return False