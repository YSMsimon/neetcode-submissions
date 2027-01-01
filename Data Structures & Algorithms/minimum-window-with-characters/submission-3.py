class Solution:
    def minWindow(self, s: str, t: str) -> str:
        dt = {}
        count = {}

        dt_match = 0
        for char in t:
            if char not in dt:
                dt[char] = 0
            dt[char] += 1
            dt_match += 1
        
        count_match = 0
        left = 0

        min_len = len(s) + 1
        min_len_st = ''

        for right in range(len(s)):
            
            if s[right] not in count:
                count[s[right]] = 0
            count[s[right]] += 1

            if s[right] in dt:
                if count[s[right]] <= dt[s[right]]:
                    count_match += 1

            while dt_match == count_match:
                
                count[s[left]] -= 1

                if s[left] in dt:
                    if dt[s[left]] > count[s[left]]:
                        count_match -= 1

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    min_len_st = s[left: right + 1]

                left += 1
        
        return min_len_st







