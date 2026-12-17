class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total % 4:
            return False
        target = total // 4
        used = [False] * len(matchsticks)
        matchsticks.sort(reverse=True)
        if matchsticks[0] > target:
            return False

        def helper(i, currSum, sides):
            if sides == 0:
                return True
            if currSum == target:
                return helper(0, 0, sides - 1)
            
            for j in range(i, len(matchsticks)):
                if not used[j] and currSum + matchsticks[j] <= target:
                    used[j] = True
                    if helper(j + 1, currSum + matchsticks[j], sides):
                        return True
                    used[j] = False
                    if currSum == 0:
                        break
            return False

        return helper(0, 0, 4)
