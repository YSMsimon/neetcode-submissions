class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        st = set(nums)
        smallest = 1

        while smallest in st:
            smallest += 1
        
        return smallest