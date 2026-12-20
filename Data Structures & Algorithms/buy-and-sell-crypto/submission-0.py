class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1
        maxProfit = 0
        while right < len(prices):
            profit = prices[right] - prices[left]
            maxProfit = max(maxProfit, profit)
            if profit < 0 :
                left += 1
                right = left + 1
            else:
                right+= 1
        return maxProfit