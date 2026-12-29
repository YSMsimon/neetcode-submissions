class Solution:
    def trap(self, height: List[int]) -> int:
        max_left = [0] * len(height)
        max_right = [0] * len(height)
        maxl = 0
        maxr = 0
        for i in range(len(height)):
            max_left[i] = maxl
            maxl = max(maxl, height[i])
        for i in range(len(height)-1, -1, -1):
            max_right[i] = maxr
            maxr = max(maxr, height[i])

        summ = 0
        for i in range(len(height)):
            count = min(max_left[i], max_right[i]) - height[i]
            if count > 0:
                summ += count

        return summ
        