class Solution:
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1
        while L <= R:
            mid = (L + R) // 2
            if nums[mid] <= nums[(mid - 1) % len(nums)]:
                return nums[mid]
            if nums[mid] < nums[R]:
                R = mid - 1
            else:
                L = mid + 1