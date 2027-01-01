class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_len = 0
        left = 0
        max_freq = 0
        dt = {}
        for right in range(len(s)):
            
            if s[right] not in dt:
                dt[s[right]] = 0
            dt[s[right]] += 1
            max_freq = max(max_freq, dt[s[right]])

            while right - left + 1 - max_freq > k:
                
                dt[s[left]] -= 1
                max_freq = 0
                for key in dt:
                    max_freq = max(max_freq, dt[key])

                left += 1
            
            max_len = max(max_len, right - left + 1)

    
        return max_len

