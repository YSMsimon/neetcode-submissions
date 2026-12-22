class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)
        i = 0
        profit = 0
        while i < length - 1:
            while i < length - 1 and prices[i] >= prices[i+1]:
                i += 1
            valley = prices[i]
            while i < length - 1 and prices[i] <= prices[i+1]:
                i += 1
            peak = prices[i]
            profit += peak - valley
        return profit