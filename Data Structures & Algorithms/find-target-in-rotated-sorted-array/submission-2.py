class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L, R = 0, len(nums) - 1
        while L <= R:
            mid = (L + R) // 2
            if target in [nums[mid], nums[R]]:
                return mid if target == nums[mid] else R
            if nums[mid] < target:
                if nums[mid] < nums[R] < target: R = mid - 1
                else: L = mid + 1
            else:
                if target < nums[R] < nums[mid]: L = mid + 1
                else: R = mid - 1
        return -1

        