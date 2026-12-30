class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        mp = {}

        for idx, num in enumerate(nums):
            
            if num in mp and idx - mp[num] <= k:
                return True
            mp[num] = idx
        return False