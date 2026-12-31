# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
'''class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder:
            return None
        root = TreeNode(preorder[0])
        mid = inorder.index(root.val)
        root.left = self.buildTree(preorder[1:mid+1], inorder[:mid])
        root.right = self.buildTree(preorder[mid+1:], inorder[mid+1:])
        return root'''
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inorder_map = {}

        for i, val in enumerate(inorder):
            inorder_map[val] = i

        def build(preStart, preEnd, inStart, inEnd):
            if preStart > preEnd or inStart > inEnd:
                return None

            root = TreeNode(preorder[preStart])

            inRoot = inorder_map[root.val]

            root.left = build(
                preStart + 1,
                preStart + (inRoot - inStart),
                inStart,
                inRoot - 1
            )

            root.right = build(
                preStart + (inRoot - inStart) + 1,
                preEnd,
                inRoot + 1,
                inEnd
            )

            return root

        return build(0, len(preorder) - 1, 0, len(inorder) - 1)
