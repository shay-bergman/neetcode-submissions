class Solution:
    def isPalindrome(self, s: str) -> bool:
        # v1:
        clean = [c.lower() for c in s if c.isalnum()]        
        return clean == clean[::-1]