class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L = maxPro = 0
        for R in range(1, len(prices)):
            while (prices[R] < prices[L]):
                L += 1
            maxPro = max(maxPro, prices[R] - prices[L])
        return maxPro
            