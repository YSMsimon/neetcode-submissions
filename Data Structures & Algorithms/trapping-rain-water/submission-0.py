class Solution:
    def trap(self, height: List[int]) -> int:
        prefix_max = 0
        prefix = [0] * len(height)
        for i in range(len(height)):
            prefix[i] = prefix_max
            prefix_max = max(height[i], prefix_max) 
        postfix_max = 0
        postfix = [0] * len(height)
        for i in range(len(height) - 1, - 1, -1):
            postfix[i] = postfix_max
            postfix_max = max(height[i], postfix_max)
        summ = 0
        for i in range(len(height)):
            min_val = min(prefix[i], postfix[i])
            if (min_val - height[i]) > 0:
                summ += min_val - height[i]
        return summ