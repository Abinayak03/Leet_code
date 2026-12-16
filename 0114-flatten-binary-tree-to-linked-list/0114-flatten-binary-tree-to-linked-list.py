# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        current = root

        while current:
            if current.left:
                # 1. Save the original right subtree
                temp = current.right

                # 2. Move the left subtree to the right
                current.right = current.left
                current.left = None

                # 3. Find the rightmost node in the moved subtree
                rightmost = current.right
                while rightmost.right:
                    rightmost = rightmost.right

                # 4. Attach the original right subtree
                rightmost.right = temp

            # 5. Move to the next node
            current = current.right

        return root