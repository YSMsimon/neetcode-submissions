class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        for i in range(len(numbers)):
            res = self.binarySearch(numbers, target - numbers[i], i + 1)
            if not res == -1:
                return [i + 1, res + 1]
    
    def binarySearch(self, numbers: List[int], num: int, left: int) -> List[int]:
        right = len(numbers) - 1
        while left <= right:
            mid = (left + right) // 2
            if numbers[mid] == num:
                return mid
            elif numbers[mid] > num:
                right = mid - 1
            else:
                left = mid + 1
        return -1 
