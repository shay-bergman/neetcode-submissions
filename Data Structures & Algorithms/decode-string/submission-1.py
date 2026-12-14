class Solution:
    def decodeString(self, s: str) -> str:  
        
        brackets, stack = {}, []
        for i in range(len(s)):
            if s[i] == '[':
                stack.append(i)
            elif s[i] == ']':
                brackets[stack.pop()] = i

        def helper(s, L, R):
            i, out, currNum, nums = L, '', '', '0123456789'
            while i <= R:
                if s[i] in nums:
                    currNum += s[i]
                elif s[i] == '[':
                    out += int(currNum) * helper(s, i+1, brackets[i] - 1)
                    currNum = ''
                    i = brackets[i]
                else:
                    out += s[i]
                i += 1
            return out

        return helper(s, 0, len(s) - 1)




       
