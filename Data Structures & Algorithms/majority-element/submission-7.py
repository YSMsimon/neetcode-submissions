class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hash_map = {}
        for n in nums:
            hash_map[n] = hash_map.get(n, 0) + 1
            if hash_map[n] > len(nums) // 2:
                return n
        