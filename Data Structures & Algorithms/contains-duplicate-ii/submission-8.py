class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        left = 0
        st = set()
        for right in range(len(nums)):
            if right - left > k:
                st.remove(nums[left])
                left += 1
            if nums[right] in st:
                return True
            st.add(nums[right])
        return False                
