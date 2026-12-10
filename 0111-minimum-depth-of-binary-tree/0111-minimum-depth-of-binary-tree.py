# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        def dfs(root):
            if not root:
                return 0
            left_ = dfs(root.left)
            right_ = dfs(root.right)

            if left_==0: 
                return right_+1
            if right_==0:
                return left_+1

            else: return min(left_, right_) + 1
        return dfs(root)