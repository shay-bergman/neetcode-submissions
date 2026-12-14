class Solution:
    def decodeString(self, s: str) -> str:
        cache = {}
        def helper(s, L, R):
            if (s, L, R) in cache:
                return cache[(s, L, R)]
            
            i, out, currNum, nums = L, '', '', '0123456789'
            while i <= R:
                if s[i] in nums:
                    currNum += s[i]
                elif s[i] == '[':
                    close = self.findClose(s, i+1)
                    for _ in range(int(currNum)):
                        out += helper(s, i+1, close-1)
                    currNum = ''
                    i = close 
                else:
                    out += s[i]
                i += 1
            cache[(s, L, R)] = out
            return out

        return helper(s, 0, len(s) - 1)


    def findClose(self, s, i):
        openB = 1
        while openB:
            if s[i] == '[':
                openB += 1
            elif s[i] == ']':
                openB -= 1
            i += 1
        return i - 1


       
