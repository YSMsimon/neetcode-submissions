class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        pointer = 1
        for right in range(1, len(nums)):
            if nums[right] != nums[right - 1]:
                nums[pointer] = nums[right]
                pointer += 1
            
        return pointer