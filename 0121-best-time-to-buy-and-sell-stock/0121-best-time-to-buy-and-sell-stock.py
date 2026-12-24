class Solution:
    def maxProfit(self, prices):

        mini = float('inf')  # Starting mein infinity
        profit = 0           # Starting profit zero

        for price in prices:

            # Ab tak ka sabse sasta price
            mini = min(mini, price)

            # Aaj sell karne par maximum profit
            profit = max(profit, price - mini)

        return profit