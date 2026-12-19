class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i, minLen = 0, min(len(word1), len(word2))
        out = []
        while i < minLen:
            out.append(word1[i])
            out.append(word2[i])
            i += 1
        out.append(word2[i:])
        out.append(word1[i:])
        return ''.join(out)
