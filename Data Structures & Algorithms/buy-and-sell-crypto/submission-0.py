class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices), 1):
            price = prices[:i+1]
            price.sort()
            profit = max(profit, (prices[i]-price[0]))
        return profit