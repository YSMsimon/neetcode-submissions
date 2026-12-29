class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        

        read = 1
        write = 1

        while read < len(nums):
            if not nums[read] == nums[read - 1]:
                nums[write] = nums[read]
                write += 1
            read += 1
        return write