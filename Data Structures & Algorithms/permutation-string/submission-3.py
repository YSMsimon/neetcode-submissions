class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        dt = {}
        count = {}

        for char in s1:
            if char not in dt:
                dt[char] = 0
            dt[char] += 1
        
        left = 0

        for right in range(len(s2)):

            if s2[right] in dt:
                if s2[right] not in count:
                    count[s2[right]] = 0
                count[s2[right]] += 1

            while right - left + 1 >= len(s1):
                if dt == count:
                    return True
                
                if s2[left] in count:
                    count[s2[left]] -= 1
                    if count[s2[left]] == 0:
                        count.pop(s2[left])
                left += 1


        return False

