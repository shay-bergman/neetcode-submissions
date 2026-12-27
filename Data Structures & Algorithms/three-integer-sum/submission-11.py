class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        out = set()
        for i in range(len(nums)-2):
            if nums[i] > 0: break
            if i > 0 and nums[i] == nums[i-1]: continue
            L, R, target = i+1, len(nums)-1, -nums[i]
            while L < R:
                if target > nums[L] + nums[R]: L += 1
                elif target < nums[L] + nums[R]: R -= 1
                else: 
                    out.add((nums[L], nums[R], -target))
                    L, R = L + 1, R - 1
        return [list(t) for t in out]
        
            
            