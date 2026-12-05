class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        maxLen = L = 0

        for R in range(len(s)):
            if s[R] not in window:
                window.add(s[R])
                maxLen = max(len(window), maxLen)
            else:
                while s[R] in window:
                    window.remove(s[L])
                    L += 1
                window.add(s[R])
                maxLen = max(len(window), maxLen)
        return maxLen