class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        hashset = set(nums)
        longest = 1
        for n in hashset:
            if n-1 in hashset:
                continue
            length = 1
            while n+1 in hashset:
                n += 1
                length +=1
            longest = max(longest, length)
        return longest
                    