class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        s = sorted(set(nums))
        i = 0 
        for n in s:
            nums[i] = n
            i += 1
        return len(s)