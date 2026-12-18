class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L = maxPro = currPro = 0
        for R in range(1, len(prices)):
            currPro = prices[R] - prices[L]
            if currPro > 0:
                maxPro = max(maxPro, currPro)
            else:
                L = R
        return maxPro
        
        