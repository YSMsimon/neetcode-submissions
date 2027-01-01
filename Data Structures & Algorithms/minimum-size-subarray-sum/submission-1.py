class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_len = len(nums) + 1
        left = 0
        summ = 0
        for right in range(len(nums)):
            
            summ += nums[right]

            while summ >= target:

                min_len = min(min_len, right - left + 1)
                
                summ -= nums[left]
                left += 1
        if min_len == len(nums) + 1:
            return 0
        return min_len