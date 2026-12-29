class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        

        dt = {}

        for num in nums:
            if num not in dt:
                dt[num] = 0
            dt[num] += 1

            if len(dt) > 1:
                for item in dt.copy():
                    dt[item] -= 1
                    if dt[item] == 0:
                        dt.pop(item)
            
        for num in dt:
            if nums.count(num) > (len(nums) // 2):
                return num
            
        