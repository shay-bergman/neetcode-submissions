class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # hashset = set()
        # for num in nums:
        #     if num in hashset:
        #         return num
        #     hashset.add(num)

        # follow up:

        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        slow2 = 0
        while slow2 != slow:
            slow = nums[slow]
            slow2 = nums[slow2]

        return slow
            
        