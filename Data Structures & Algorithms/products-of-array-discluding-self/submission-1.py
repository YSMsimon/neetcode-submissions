class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lst = [1] * len(nums)
        multiple = 1
        for i in range(len(nums)):
            if not i == 0:
                multiple *= nums[i - 1]
                lst[i] = multiple
        multiple = 1
        for i in range(len(nums)-1, -1, -1):
            if not i == len(nums) - 1:
                multiple *= nums[i + 1]
                lst[i] *= multiple
        return lst