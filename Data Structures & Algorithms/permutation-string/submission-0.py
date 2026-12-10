class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        histS1, histS2 = {}, {}
        for i in range(len(s1)):
            histS1[s1[i]] = 1 + histS1.get(s1[i], 0)
            histS2[s2[i]] = 1 + histS2.get(s2[i], 0)
        
        if histS1 == histS2:
            return True
        
        L = 0
        for R in range(len(s1), len(s2)):
            histS2[s2[R]] = 1 + histS2.get(s2[R], 0)
            histS2[s2[L]] -= 1
            if histS2[s2[L]] == 0:
                del histS2[s2[L]]
            L += 1
            
            if histS1 == histS2:
                return True
            
        return False