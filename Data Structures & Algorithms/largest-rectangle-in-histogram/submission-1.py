class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxx = 0
        stack = []
        for i, cur_height in enumerate(heights):
            index = i
            while stack and stack[-1][0] > heights[i]:
                height, index = stack.pop()
                maxx = max(maxx, (i-index) * height)
            stack.append((heights[i], index))
        
        index = len(heights)
        while stack:
            height, i = stack.pop()
            maxx = max(maxx, (index - i) * height)
        
        return maxx