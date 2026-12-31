# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack = []
        curr = root
        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            curr = stack.pop()
            k-=1
            if k==0:
                return curr.val
            curr = curr.right


        '''self.count = k
        def dfs(root):
            if not root:
                return
            left = dfs(root.left)
            if left is not None:
                return left
            self.count-=1
            if self.count == 0:
                return root.val
            return dfs(root.right)
        return dfs(root)'''
        '''class Solution:
    def kthSmallest(self, root, k):
        self.count = 0
        self.res = None

        def inorder(node):
            if not node or self.res:
                return
            inorder(node.left)
            self.count += 1
            if self.count == k:
                self.res = node
                return
            inorder(node.right)

        inorder(root)
        return self.res.val'''