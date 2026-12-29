# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        return self.dfs(root, key)
        
    def dfs(self, root, key):
        if not root:
            return None

        if key < root.val:
            root.left = self.dfs(root.left, key)

        elif key > root.val:
            root.right = self.dfs(root.right, key)

        else:
            if not root.left and not root.right:
                return None

            elif not root.left:
                return root.right

            elif not root.right:
                return root.left

            # Successor logic
            successor = root.right
            while successor.left:
                successor = successor.left

            root.val = successor.val
            root.right = self.dfs(root.right, successor.val)

        return root