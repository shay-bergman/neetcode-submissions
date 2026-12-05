# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def check(root):
            if not root:
                return True, 0
            
            balanced_right, height_right = check(root.right) 
            balanced_left, height_left = check(root.left)
            height_right += 1
            height_left += 1

            is_balanced = (balanced_right and balanced_left) and (abs(height_right - height_left) <= 1)
            curr_height = max(height_right, height_left)
            
            return is_balanced, curr_height 
        
        return check(root)[0]
                

