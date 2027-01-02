class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        row_top = 0
        row_bottom = len(matrix) - 1

        while row_top <= row_bottom:
            mid = (row_top + row_bottom) // 2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                left = 0
                right = len(matrix[mid]) - 1
                while left <= right:
                    mid_mid = (left + right) // 2
                    if matrix[mid][mid_mid] == target:
                        return True
                    elif matrix[mid][mid_mid] > target:
                        right = mid_mid - 1
                    else:
                        left = mid_mid + 1
                return False
            elif target > matrix[mid][-1]:
                row_top = mid + 1
            else:
                row_bottom = mid - 1
        return False