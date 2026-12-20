class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        c1 = m - 1
        c2 = n - 1
        pointer = m + n - 1
        while c1 >= 0 and c2 >= 0:
            if nums1[c1] > nums2[c2]:
                nums1[pointer] = nums1[c1]
                c1 -= 1
            else:
                nums1[pointer] = nums2[c2]
                c2 -= 1
            pointer -= 1
        while c2 >= 0:
            nums1[pointer] = nums2[c2]
            c2 -= 1
            pointer -= 1
        return nums1