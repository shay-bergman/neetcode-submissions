class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        k += 1
        window = set()
        for i in range(min(k, len(nums))):
            if nums[i] in window:
                return True
            window.add(nums[i])
        
        if k >= len(nums):
            return False
        
        for i in range(k, len(nums)):
            window.remove(nums[i - k])
            if nums[i] in window:
                return True
            window.add(nums[i])
        
        return False

        