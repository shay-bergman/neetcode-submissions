class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        L, I, R = 0, 0, len(nums) - 1
        while I <= R:
            if nums[I] == 0:
                nums[L], nums[I] = nums[I], nums[L] 
                L += 1
                I += 1
            elif nums[I] == 2:
                nums[R], nums[I] = nums[I], nums[R] 
                R -= 1
            else:
                I += 1
        
        