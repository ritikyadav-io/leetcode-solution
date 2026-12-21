class Solution:
    def maxProfit(self, prices):
        profit = 0
        for i in range(1, len(prices)):
            # Agar aaj ka price kal se zyada hai, toh profit add kar lo
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]
        return profit
