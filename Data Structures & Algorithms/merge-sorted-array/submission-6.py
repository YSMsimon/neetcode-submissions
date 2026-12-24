class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        index = n + m - 1
        n1_index = m - 1
        n2_index = n - 1

        while n1_index >= 0 and n2_index >= 0:
            if nums1[n1_index] > nums2[n2_index]:
                nums1[index] = nums1[n1_index]
                n1_index -= 1
            else:
                nums1[index] = nums2[n2_index]
                n2_index -= 1
            index -= 1

        while n2_index >= 0:
            nums1[index] = nums2[n2_index]
            n2_index -= 1
            index -= 1
        
        
