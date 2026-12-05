# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def helper(lowerBound, root, upperBound):
            if not root:
                return True
            if not (lowerBound < root.val < upperBound):
                return False

            return (helper(lowerBound, root.left, root.val) and
                    helper(root.val, root.right, upperBound))
        
        return helper(float('-inf'), root, float('inf'))
        