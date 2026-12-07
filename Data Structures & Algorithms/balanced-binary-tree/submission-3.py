# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def helper(root):
            if not root:
                return True, 0
            leftB, leftH = helper(root.left)
            rightB, rightH = helper(root.right)
            if not (leftB and rightB):
                return False, 0
            return abs(leftH - rightH) <= 1, 1 + max(leftH, rightH)
        return helper(root)[0]
