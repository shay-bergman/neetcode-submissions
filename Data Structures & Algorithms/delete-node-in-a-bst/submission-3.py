# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root: 
            return None

        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)    
        else:
            if not root.right:
                return root.left
            elif not root.left:
                return root.right
            else:
                min_val = self.findMin(root.right)
                root.val = min_val.val
                root.right = self.deleteNode(root.right, min_val.val)
        
        return root
    
    
    def findMin(self, root: Optional[TreeNode]):
        if not root:
            return None
        curr = root
        while curr.left:
            curr = curr.left
        return curr