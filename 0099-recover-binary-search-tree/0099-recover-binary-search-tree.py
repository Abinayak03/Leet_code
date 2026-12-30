# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        self.first = None
        self.mid = None
        self.prev = TreeNode(float('-inf'))
        self.last = None

        self.finder(root)
        if self.last:
            self.first.val, self.last.val = self.last.val, self.first.val
        else:
            self.first.val, self.mid.val = self.mid.val, self.first.val

    def finder(self, root):
        if not root:
            return
        self.finder(root.left)
        if root.val < self.prev.val:
            if self.first == None:
                self.first = self.prev
                self.mid = root
            else:
                self.last = root
        self.prev = root
        self.finder(root.right)