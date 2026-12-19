class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = L = 0
        freqs = {}
        for R in range(len(s)):
            freqs[s[R]] = 1 + freqs.get(s[R], 0)
            while (R - L + 1) - max(freqs.values()) > k:
                freqs[s[L]] -= 1
                L += 1
            longest = max(longest, R - L + 1)
        return longest



        