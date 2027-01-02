class Solution:
    def validPalindrome(self, s: str) -> bool:
        L, R = 0, len(s) - 1
        while L < R:
            if s[L] != s[R]:
                return (self.isPali(s, L + 1, R) or
                       self.isPali(s, L, R - 1))
            L, R = L + 1, R - 1
        return True
    
    def isPali(self, s, L, R):
        while L < R:
            if s[L] != s[R]: return False
            L, R = L + 1, R - 1
        return True
                
