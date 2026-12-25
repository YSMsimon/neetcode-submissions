class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        no_dup = set(nums)
        longest = 0 
        for num in no_dup:
            if num - 1 in no_dup:
                continue
            else:
                n = num
                while n + 1 in no_dup:
                    n += 1
                longest = max(longest, n - num + 1)
        return longest
        