# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        return self.pathSumHelper(root, targetSum, 0)


    def pathSumHelper(self, root, targetSum, currSum):
        if not root:
            return False

        currSum += root.val
        
        if (currSum == targetSum) and not root.right and not root.left:
            return True
        
        return self.pathSumHelper(root.right, targetSum, currSum) or self.pathSumHelper(root.left, targetSum, currSum)

        

