class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        results = set()
        for i in range(len(sorted_nums)-2):
            head, tail = i+1, len(sorted_nums)-1
            target = -1*sorted_nums[i]
            while head < tail:
                cur_sum = sorted_nums[head] + sorted_nums[tail]
                cur_return_val = (sorted_nums[i], sorted_nums[head], sorted_nums[tail])
                if cur_sum == target:
                    results.add(cur_return_val)
                    tail -= 1
                elif cur_sum > target:
                    tail -= 1
                else:
                    head += 1 
        return [list(t) for t in results]