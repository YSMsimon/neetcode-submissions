class Solution:
    def trap(self, height: List[int]) -> int:
        max_left = [0] * len(height)
        max_right = [0] * len(height)
        maxl = height[0]
        maxr = height[-1]
        summ = 0
        left = 0
        right = len(height) - 1
        while left < right:

            if maxl > maxr:
                right -= 1
                count = maxr - height[right]
                if count > 0:
                    summ += count
                maxr = max(maxr, height[right])
            else:
                left += 1
                count = maxl - height[left]
                if count > 0:
                    summ += count
                maxl = max(maxl, height[left])

        return summ

        