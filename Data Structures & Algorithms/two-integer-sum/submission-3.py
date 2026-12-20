class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        st = {}
        for idx, num in enumerate(nums):
            diff = target - num
            if diff in st:
                return [st[diff], idx]
            st[num] = idx
        return []