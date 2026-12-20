class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        last = m + n -1
        c1 = m - 1
        c2 = n - 1
        while c1 >= 0 and c2 >= 0:
            if nums1[c1] > nums2[c2]:
                nums1[last] = nums1[c1]
                c1 -= 1
            else:
                nums1[last] = nums2[c2]
                c2 -= 1
            last -= 1
        while c2 >= 0:
            nums1[last] = nums2[c2]
            c2 -= 1
            last -= 1
        return nums1
        