class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = left + 1
        max_profit = 0
        while right < len(prices):
            profit = prices[right] - prices[left]
            max_profit = max(profit, max_profit)
            if profit < 0:
                left = right
                right = left + 1
            else:
                right += 1
        return max_profit