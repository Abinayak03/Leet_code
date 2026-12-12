# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        ans = []
        self.dfs(root, targetSum, [], ans)
        return ans
    def dfs(self,  root, targetSum, level, ans):
        if not root:
            return 
        level.append(root.val)
        if not root.left and not root.right:
            if targetSum==root.val:
                ans.append(level[:])
        self.dfs(root.left, targetSum-root.val, level, ans) 
        self.dfs(root.right, targetSum-root.val, level, ans)
        level.pop()