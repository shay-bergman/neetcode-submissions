class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
        def helper(amount):
            if amount < 0:
                return float('inf')
            if not amount:
                return 0
            if amount in cache:
                return cache[amount]
            
            res = float('inf')
            for coin in coins:
                res = min(res, helper(amount - coin))
            cache[amount] = res + 1
            return res + 1  
        res = helper(amount)
        return -1 if res == float('inf') else res