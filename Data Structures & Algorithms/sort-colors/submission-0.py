class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        lst = [0] * 3
        for num in nums:
            lst[num] += 1
        k = 0
        i = 0
        for _ in range(3):
            while lst[k] > 0:
                nums[i] = k
                lst[k] -= 1
                i += 1
            k += 1