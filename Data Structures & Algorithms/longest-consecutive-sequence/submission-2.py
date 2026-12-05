class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        hashset = set(nums)
        longest = 1
        for n in hashset:
            if n-1 in hashset:
                continue
            else:
                cur = 1
                i = 1
                while n+i in hashset:
                    cur +=1
                    if cur > longest:
                        longest = cur
                    i +=1
        return longest
                    