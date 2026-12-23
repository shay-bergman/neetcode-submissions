# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.helper(root)[1]
        
    def helper(self, root):
        if not root:
            return 0, True
        
        leftH, leftB = self.helper(root.left)
        rightH, rightB = self.helper(root.right)

        if leftB and rightB and abs(leftH - rightH) <= 1:
            return 1 + max(leftH, rightH), True
        return 0, False
        