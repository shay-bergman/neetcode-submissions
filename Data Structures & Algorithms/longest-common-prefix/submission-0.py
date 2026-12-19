class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prev = strs[0]
        for s in strs[1:]:
            common = []
            for i in range(min(len(s), len(prev))):
                if s[i] == prev[i]:
                    common.append(s[i])
                else:
                    break
            prev = ''.join(common)
        return prev