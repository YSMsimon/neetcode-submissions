class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dt = {}
        for num in nums:
            if num not in dt:
                dt[num] = 0
            dt[num] += 1
            if len(dt) >= 2:
                for num in dt.copy():
                    dt[num] -= 1
                    if dt[num] == 0:
                        dt.pop(num)
        
        for num in dt:
            return num