class Solution:
    def longestPalindrome(self, s: str) -> str:
        start = longest = 0
        for i in range(len(s)):
            L1, length1 = self.findMax(i, i, s)
            L2, length2 = self.findMax(i, i+1, s)
            longest = max(length1, length2, longest)
            if length1 == longest:
                start = L1
            elif length2 == longest:
                start = L2
        return s[start: start + longest]

    def findMax(self, L, R, s):
        length = 0
        while L >= 0 and R < len(s) and s[L] == s[R]:
            length = R - L + 1
            L -= 1
            R += 1
        return L + 1, length


