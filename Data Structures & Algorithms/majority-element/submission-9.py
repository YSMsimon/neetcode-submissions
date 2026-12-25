class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        


        dt = {}

        for num in nums:
            if num not in dt:
                dt[num] = 0
            dt[num] += 1

            if len(dt) > 1:
                for key in dt.copy():
                    dt[key] -= 1
                    if dt[key] == 0:
                        dt.pop(key)
        
        for key in dt:
            if nums.count(key) > (len(nums) // 2):
                return key