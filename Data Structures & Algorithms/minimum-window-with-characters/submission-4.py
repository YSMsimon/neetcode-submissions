class Solution:
    def minWindow(self, s: str, t: str) -> str:
        dt = {}
        count = {}

        min_len = len(s) + 1
        min_str = ''

        left = 0
        dt_match = 0
        count_match = 0

        for char in t:
            if char not in dt:
                dt[char] = 0
            dt[char] += 1
            dt_match += 1
        
        for right in range(len(s)):

            if s[right] in dt:
                if s[right] not in count:
                    count[s[right]] = 0
                count[s[right]] += 1

                if dt[s[right]] >= count[s[right]]:
                    count_match += 1

            while dt_match == count_match:

                if s[left] in dt:
                    count[s[left]] -= 1
                    if dt[s[left]] > count[s[left]]:
                        count_match -= 1

                if right - left + 1 < min_len:
                    min_str = s[left: right + 1]
                    min_len = right - left + 1

                left += 1

        
        return min_str