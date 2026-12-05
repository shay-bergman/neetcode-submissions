class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hist = {}
        L = maxLen = 0

        for R in range(len(s)):
            hist[s[R]] = 1 + hist.get(s[R], 0)
            while (R - L + 1) - max(hist.values()) > k:
                hist[s[L]] -= 1
                L += 1
            maxLen = max(maxLen, R - L + 1)
        return maxLen
        