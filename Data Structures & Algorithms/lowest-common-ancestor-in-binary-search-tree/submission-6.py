# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        vals = [p.val, q.val]
        while root:
            if root.val in vals or (min(vals) < root.val < max(vals)):
                return root
            elif root.val > max(vals):
                root = root.left
            else:
                root = root.right