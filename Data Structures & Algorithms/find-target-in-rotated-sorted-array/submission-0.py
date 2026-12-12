class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L, R = 0, len(nums) - 1
        while L <= R:
            mid = (L + R) // 2
            for i in [mid, R]:
                if nums[i] == target:
                    return i
            if nums[mid] < target:
                if target < nums[R] or nums[mid] > nums[R]:
                    L = mid + 1
                else:
                    R = mid - 1
            else:
                if target > nums[R] or nums[mid] < nums[R]:
                    R = mid - 1
                else:
                    L = mid + 1
        return -1
                 


        