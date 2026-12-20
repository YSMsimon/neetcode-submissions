class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        left = 0
        right = left + 1
        while right < len(prices):
            profit = prices[right] - prices[left]
            if profit < 0:
                left = right
            else:
                right += 1
            max_profit = max(max_profit, profit)
        return max_profit