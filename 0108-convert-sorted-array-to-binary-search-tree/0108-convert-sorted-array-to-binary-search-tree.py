# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        n = len(nums)
        def BST(nums, left, right):
            if left > right:
                return None
            mid = (left+right)//2
            node = TreeNode(nums[mid])
            node.left = BST(nums, left, mid-1)
            node.right = BST(nums, mid+1, right)
            return node
        return BST(nums, 0, n-1)