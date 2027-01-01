class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        left = 0
        right = len(arr) - k

        while left < right:
            mid = (left + right) // 2

            if arr[mid + k] - x >= x - arr[mid]:
                right = mid
            else:
                left = mid + 1

        return arr[left: left + k]