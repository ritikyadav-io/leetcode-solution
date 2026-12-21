class Solution:
    def maxProfit(self, prices):
        min_price = prices[0]  # Pehle din ka price hi sabse sasta maan lo
        max_profit = 0
        
        for price in prices:
            min_price = min(min_price, price)              # Sabse sasta buying price update karo
            max_profit = max(max_profit, price - min_price) # Max profit check karo
            
        return max_profit
