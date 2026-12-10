# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def dfs(root):
            if not root:
                return 0
            left_ = dfs(root.left)
            right_ = dfs(root.right)
            if left_ == -1 or right_ == -1:
                return -1
            if abs(left_ - right_) <= 1:
                return max(left_, right_) + 1
            else: return -1
        return dfs(root)!=-1