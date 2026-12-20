class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_index = {}
        for idx, i in enumerate(nums):
            diff = target - i

            if diff in num_to_index:
                return [num_to_index[diff], idx]
            
            num_to_index[i] = idx