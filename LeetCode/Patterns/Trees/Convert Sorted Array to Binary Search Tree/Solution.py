# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        root = None
        def insert(root,k):
            if root == None:
                return TreeNode(k)
            elif root.val < k:
                root.right = insert(root.right,k)
            else:
                root.left = insert(root.left,k)
            return root
        
        for i in nums:
            root = insert(root,i)
        return root