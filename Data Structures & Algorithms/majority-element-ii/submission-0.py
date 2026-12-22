class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        dt = {}
        lst = []
        length = len(nums)
        exist = set()
        for num in nums:
            if num not in exist:
                if num not in dt:
                    dt[num] = 0
                dt[num] += 1
                if dt[num] > (length // 3):
                    lst.append(num)
                    exist.add(num)
        return lst
