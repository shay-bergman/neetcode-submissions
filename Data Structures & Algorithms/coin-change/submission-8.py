class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
        def helper(i, amount):
            if i >= len(coins) or amount < 0:
                return float('inf')
            if not amount:
                return 0
            if (i, amount) in cache:
                return cache[(i, amount)]
            
            use = 1 + helper(i, amount - coins[i])
            skip = helper(i + 1, amount)
            cache[(i, amount)] = min(use, skip)
            return cache[(i, amount)]    
        res = helper(0, amount)
        return -1 if res == float('inf') else res
        