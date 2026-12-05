class Solution:
    def isPalindrome(self, s: str) -> bool:
        # # v1:
        # clean = [c.lower() for c in s if c.isalnum()]        
        # return clean == clean[::-1]

        # v2:
        head = 0
        tail = len(s)-1
        while head < tail:
            while head < tail and not s[head].isalnum():
                head += 1
            while head < tail and not s[tail].isalnum():
                tail -= 1
            if s[head].lower() != s[tail].lower():
                return False
            head += 1
            tail -= 1
        return True 