# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        MIN_VAL = -101

        def helper(root, par):
            if not root:
                return 0
            res = helper(root.right, max(par, root.val))
            res += helper(root.left, max(par, root.val))
            return res + 1 if root.val >= par else res
        
        return helper(root, MIN_VAL)
        