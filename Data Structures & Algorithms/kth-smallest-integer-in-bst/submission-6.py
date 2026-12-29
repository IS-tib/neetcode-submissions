# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = [0]
        def inorder(node):
            if not node:
                return None
            result = inorder(node.left)
            if result is not None:
                return result
            count[0] += 1
            if count[0] == k:
                return node.val
            return inorder(node.right)
        return inorder(root)



        
        