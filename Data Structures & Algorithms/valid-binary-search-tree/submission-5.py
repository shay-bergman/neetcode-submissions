# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.valid(root, float('-inf'), float('inf'))

    def valid(self, root, botLim, topLim):
        if not root:
            return True
        if not (botLim < root.val < topLim):
            return False
        return (self.valid(root.right, root.val, topLim) and
                self.valid(root.left, botLim, root.val))

