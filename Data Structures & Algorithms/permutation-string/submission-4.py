class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        dt = {}
        count = {}
        dt_match = 0
        count_match = 0

        for char in s1:
            if char not in dt:
                dt[char] = 0
            dt[char] += 1
            dt_match += 1

        left = 0

        for right in range(len(s2)):

            if s2[right] in dt:
                if s2[right] not in count:
                    count[s2[right]] = 0
                count[s2[right]] += 1
                if dt[s2[right]] >= count[s2[right]]:
                    count_match += 1

            while right - left + 1 >= len(s1):
                if dt_match == count_match:
                    return True
                
                if s2[left] in count:
                    count[s2[left]] -= 1
                    if dt[s2[left]] > count[s2[left]]:
                        count_match -= 1
                    if count[s2[left]] == 0:
                        count.pop(s2[left])
                    
                left += 1


        return False

