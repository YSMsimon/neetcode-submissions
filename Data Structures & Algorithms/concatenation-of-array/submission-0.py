class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        length = len(nums)
        new_list = [0] * length * 2
        for idx, num in enumerate(nums):
            new_list[idx] =  num
            new_list[idx + length] = num
        return new_list
            