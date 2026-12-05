class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit, buying_price, selling_price = 0, 0, 1
        while (selling_price < len(prices)):
            if (prices[selling_price] < prices[buying_price]):
                buying_price, selling_price = selling_price, selling_price+1
            else:
                max_profit = max(max_profit, prices[selling_price]-prices[buying_price])
                selling_price += 1
        return max_profit
        


    
