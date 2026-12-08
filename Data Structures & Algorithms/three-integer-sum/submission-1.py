class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        out = []
        for i in range(len(nums)):
            # solve 2 sum with -nums[i] as target
            hashset = set()
            target = -1 * nums[i]
            for j in range(i+1, len(nums)):
                if (target - nums[j]) in hashset:
                    out.append([nums[i], target - nums[j], nums[j]])
                hashset.add(nums[j])
        # Deduplicate results if any duplicates still remain
        return [list(t) for t in {tuple(sorted(x)) for x in out}]