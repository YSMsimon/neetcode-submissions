class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dt = {0 : 1}
        prefix = 0
        summ = 0 
        for num in nums:
            prefix += num
            if prefix - k in dt:
                summ += dt[prefix - k]
            if prefix not in dt:
                dt[prefix] = 0
            dt[prefix] += 1
        return summ