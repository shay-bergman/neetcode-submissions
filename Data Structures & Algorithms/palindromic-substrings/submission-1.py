class Solution:
    def countSubstrings(self, s: str) -> int:
        
        count = len(s)
        for i in range(len(s)):
            # first pass - uneven length pali
            L, R = i-1, i+1
            while L >= 0 and R < len(s) and s[L] == s[R]:
                count += 1
                L -= 1
                R += 1
            # second pass - even length pali    
            L, R = i, i+1
            while L >= 0 and R < len(s) and s[L] == s[R]:
                count += 1
                L -= 1
                R += 1
        
        return count
        
        
        