# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        curr, stack, nums = root, [], []
        while curr or stack:
            if curr:
                stack.append(curr)
                curr = curr.left
            else:
                curr = stack.pop()
                nums.append(curr.val)
                curr = curr.right
        
        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                return False
        return True

        