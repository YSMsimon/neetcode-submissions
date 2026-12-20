class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        s = sorted(set(nums))
        for idx, n in enumerate(s):
            nums[idx] = n
        return len(s)