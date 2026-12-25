# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        self.i = 0
        return self.build(preorder, float('-inf'), float('inf'))

    def build(self, preorder, mini, maxi):
        if self.i == len(preorder) or preorder[self.i] <= mini or preorder[self.i] >= maxi:
            return
        node = TreeNode(preorder[self.i])
        self.i += 1
        node.left = self.build(preorder, mini, node.val)
        node.right = self.build(preorder, node.val, maxi)
        return node
        