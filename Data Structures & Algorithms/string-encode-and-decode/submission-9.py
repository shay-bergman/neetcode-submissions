class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for s in strs:
            encoded += str(len(s)) + '#' + s
        return encoded

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded = []
        while i < len(s):

            currStrLen = ''
            while s[i] != '#':
                currStrLen += s[i]
                i += 1

            currStr = ''
            length = int(currStrLen) + 1
            for j in range(1, length):
                currStr += s[i+j]
            decoded.append(currStr)
            i += length
        return decoded
            




