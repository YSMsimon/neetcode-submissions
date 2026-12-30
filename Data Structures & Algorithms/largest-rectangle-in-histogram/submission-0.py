class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxx = 0

        for idx, height in enumerate(heights):
            pre_idx = idx
            while stack and stack[-1][1] > height:
                pre_idx, prev_height = stack.pop()
                maxx = max(maxx, (idx - pre_idx) * prev_height)
            stack.append((pre_idx, height))

        i = len(heights)
        while stack:
            idx, height = stack.pop()
            maxx = max(maxx, (i - idx) * height)
        
        return maxx

        