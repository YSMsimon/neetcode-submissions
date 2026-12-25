class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dt = {}

        for num in nums:
            if num not in dt:
                dt[num] = 0
            dt[num] += 1
        
        count = [[] for _ in range(len(nums) + 1)]

        for num in dt:
            count[dt[num]].append(num)
        res = []
        for i in range(len(count)-1, 0, -1):
            for num in count[i]:
                res.append(num)
                if len(res) == k:
                    return res