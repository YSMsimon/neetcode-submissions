class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dt = {}
        for num in nums:
            if num not in dt:
                dt[num] = 0
            dt[num] += 1
            if len(dt) >= 3:
                for key in dt.copy():
                    dt[key] -= 1
                    if dt[key] == 0:
                        dt.pop(key)
        lst = []
        for num in dt:
            if nums.count(num) > (len(nums) // 3):
                lst.append(num)
        return lst

            

                
                