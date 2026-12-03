class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices), 1):
            price = min(prices[:i+1])
            profit = max(profit, (prices[i]-price))
        return profit