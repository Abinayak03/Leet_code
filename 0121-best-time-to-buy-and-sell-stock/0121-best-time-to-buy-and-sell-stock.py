class Solution:
    def maxProfit(self, prices: list[int]) -> int:
       min_ = prices[0]
       profit = 0
       n = len(prices)
       for i in range(1, n):
            profit = max(profit, prices[i]-min_)
            min_ = min(min_, prices[i]) 
       return profit

       
        

    