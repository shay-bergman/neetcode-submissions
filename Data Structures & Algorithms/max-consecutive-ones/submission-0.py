class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxseq, currseq = 0, 0
        for num in nums:
            if num == 1:
                currseq += 1
                maxseq = max(maxseq, currseq)
            else:
                currseq = 0
        
        return maxseq
        