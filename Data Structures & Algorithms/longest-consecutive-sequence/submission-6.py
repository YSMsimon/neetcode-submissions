class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest = 0
        for num in nums:
            if not num - 1 in nums:
                count = 1
                while num + count in nums:
                    count += 1
                longest = max(longest, count)
        return longest