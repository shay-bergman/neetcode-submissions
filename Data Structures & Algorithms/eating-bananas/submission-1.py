class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        options = range(1, max(piles) + 1)

        l, r = 0, len(options) - 1
        while l < r:
            mid = (l+r)//2 
            res = self.isgood(piles, options[mid])
            if res > h:
                l = mid + 1
            else:
                r = mid
        return options[l]
            
    def isgood(self, piles: List[int], k: int):
        hours = 0
        for p in piles:
            hours += -(-p//k)
        return hours
