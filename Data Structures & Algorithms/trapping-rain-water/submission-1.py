class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        count = 0
        max_left = height[left]
        max_right = height[right]
        while left < right:
            if max_left <= max_right:
                left += 1
                num = max_left - height[left]
                if num > 0:
                    count += num
                max_left = max(max_left, height[left])
            else:
                right -= 1
                num = max_right - height[right]
                if num > 0:
                    count += num
                max_right = max(max_right, height[right])
        return count
