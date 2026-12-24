class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        out = set()
        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i-1]:
                continue
            target = -1 * nums[i]
            L, R = i+1, len(nums)-1
            while L < R:
                if (nums[L] + nums[R]) < target:
                    L += 1
                elif (nums[L] + nums[R]) > target:
                    R -= 1
                else:
                    out.add(tuple([nums[i], nums[L], nums[R]]))
                    L += 1
                    R -= 1
        return [list(t) for t in out]
        