class Solution:
    def findMin(self, nums: List[int]) -> int:
        L, R = 0, len(nums) - 1
        while L <= R:
            mid = (L + R) // 2
            for i in [L, mid]:
                if nums[i] <= nums[(i - 1) % len(nums)]:
                    return nums[i]
            if nums[mid] < nums[L]:
                R = mid - 1
            else:
                L = mid + 1

        