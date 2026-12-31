class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        left = 0
        for right in range(len(arr)):

            while right - left + 1 > k:
                if x - arr[left] <= arr[right] - x:
                    return arr[left: right]
                left += 1
            
        return arr[left: right + 1]