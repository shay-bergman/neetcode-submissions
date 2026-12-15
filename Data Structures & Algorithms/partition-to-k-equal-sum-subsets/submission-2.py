class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if total % k != 0:
            return False

        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False

        buckets = [0] * k

        def backtrack(i: int) -> bool:
            if i == len(nums):
                return True

            for b in range(k):
                # A bucket can't exceed the required sum.
                if buckets[b] + nums[i] <= target:
                    buckets[b] += nums[i]

                    if backtrack(i + 1):
                        return True

                    buckets[b] -= nums[i]

                if buckets[b] == 0:
                    break

            return False

        return backtrack(0)