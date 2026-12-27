class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        left_max = height[left]
        right_max = height[right]
        count = 0
        while left < right:
            if left_max >= right_max:
                right -= 1
                num = right_max - height[right]
                if num > 0:
                    count += num
                right_max = max(right_max, height[right])
            else:
                left += 1
                num = left_max - height[left]
                if num > 0:
                    count += num
                left_max = max(left_max, height[left])
        return count