class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        dt = {}
        for num in nums:
            if num not in dt:
                dt[num] = 0
            dt[num] += 1
        
        lst = [[] for i in range(len(nums) + 1)]

        for num in dt:
            lst[dt[num]].append(num)
        res = []
        for i in range(len(lst)- 1, 0, - 1):
            for num in lst[i]:
                if len(res) >= k:
                    return res
                res.append(num)
        return res