class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry, out = 1, []
        for d in digits[::-1]:
            out.append((d + carry) % 10)
            carry = (d + carry) // 10
        if carry: out.append(1)
        return out[::-1]


        