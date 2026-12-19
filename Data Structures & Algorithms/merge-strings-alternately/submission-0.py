class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i, minLen = 0, min(len(word1), len(word2))
        out = ''
        while i < minLen:
            out += word1[i] + word2[i]
            i += 1
        if len(word1) < len(word2):
            out += word2[i:]
        elif len(word2) < len(word1):
            out += word1[i:]
        return out
