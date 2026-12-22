# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        k = TreeNode(val)
        if not root: return k
        curr = root
        while curr:
            if curr.val > val:
                if curr.left is None:
                    curr.left = k
                    break
                curr = curr.left
            else:
                if curr.right is None:
                    curr.right = k
                    break
                curr = curr.right
        return root