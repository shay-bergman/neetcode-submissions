class Solution:
    def partition(self, s: str) -> List[List[str]]:
        curr, out = [], []

        def helper(i):
            if i >= len(s):
                out.append(curr.copy())
                return
            for j in range(i, len(s)):
                sub = s[i : j + 1]
                if sub == sub[::-1]:
                    curr.append(sub)
                    helper(j + 1)
                    curr.pop()

        helper(0)
        return out