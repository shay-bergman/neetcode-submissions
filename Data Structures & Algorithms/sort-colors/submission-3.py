class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        hist = {0: 0, 1: 0, 2: 0}
        for n in nums:
            hist[n] += 1 
        
        i = 0
        for n in [0, 1, 2]:
            for j in range(hist[n]):
                nums[i] = n
                i += 1
        