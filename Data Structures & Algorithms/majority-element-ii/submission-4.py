class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        dt = {}
        for num in nums:
            if num not in dt:
                dt[num] = 0
            dt[num] += 1

            if len(dt) >= 3:
                for num in dt.copy():
                    dt[num] -= 1
                    if dt[num] == 0:
                        dt.pop(num)            
        res = []
        for num in dt:
            if nums.count(num) > (len(nums) // 3):
                res.append(num)
                
        return res


                    
        