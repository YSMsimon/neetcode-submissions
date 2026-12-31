class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        mp = {}
        window_size = 0
        window = {}
        for char in s1:
            if char not in mp:
                mp[char] = 0
            mp[char] += 1
            window_size += 1

        for right in range(len(s2)):

            while (right - left + 1) > window_size:
                window[s2[left]] -= 1
                if window[s2[left]] == 0:
                    window.pop(s2[left])
                left += 1
            
            if s2[right] not in window:
                window[s2[right]] = 0
            window[s2[right]] += 1

            if window == mp:
                return True

        return False
 
        
