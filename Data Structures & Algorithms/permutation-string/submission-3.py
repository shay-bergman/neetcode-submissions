class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        histS1, histS2 = {}, {}
        for c in s1:
            histS1[c] = 1 + histS1.get(c, 0)

        L = 0
        for R in range(len(s2)):
            histS2[s2[R]] = 1 + histS2.get(s2[R], 0)
            if R - L + 1 > len(s1):
                histS2[s2[L]] -= 1
                if histS2[s2[L]] == 0:
                    del histS2[s2[L]]
                L += 1
            
            if histS1 == histS2:
                return True

        return False