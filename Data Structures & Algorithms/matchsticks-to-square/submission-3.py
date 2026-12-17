class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total % 4:
            return False
        target = total // 4
        buckets = [0] * 4
        matchsticks.sort(reverse=True)
        if matchsticks[0] > target:
            return False
        
        def helper(i):
            if i == len(matchsticks):
                return True
            for j in range(4):
                if matchsticks[i] + buckets[j] <= target:
                    buckets[j] += matchsticks[i]
                    if helper(i + 1):
                        return True
                    buckets[j] -= matchsticks[i]
                if not buckets[j]:
                    break
            return False
        
        return helper(0)
