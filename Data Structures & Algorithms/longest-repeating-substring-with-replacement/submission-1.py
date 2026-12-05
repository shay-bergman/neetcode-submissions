class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = longest = 0
        charCount = {}
        for R in range(len(s)):
            charCount[s[R]] = 1 + charCount.get(s[R], 0)
            mostFrequent = max(charCount.values())
            while ((R - L + 1) - mostFrequent) > k:
                charCount[s[L]] -= 1
                L += 1
                mostFrequent = max(charCount.values())
            longest = max(longest, R - L + 1)
        return longest
        