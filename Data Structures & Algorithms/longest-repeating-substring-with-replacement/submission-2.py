class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = longest = 0
        charCount = {}
        for R in range(len(s)):
            charCount[s[R]] = 1 + charCount.get(s[R], 0)
            while ((R - L + 1) - max(charCount.values())) > k:
                charCount[s[L]] -= 1
                L += 1
            longest = max(longest, R - L + 1)
        return longest
        