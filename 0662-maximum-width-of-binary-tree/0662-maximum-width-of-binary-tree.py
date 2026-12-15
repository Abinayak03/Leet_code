# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        queue = deque([[root, 0]])
        ans = 0
        while queue:
            size = len(queue)
            first = queue[0][1]
            last = 0
            for i in range(size):
                node, idx = queue.popleft()
                last = idx
                if node.left:
                    queue.append([node.left, 2*idx])
                if node.right:
                    queue.append([node.right, 2*idx+1])
            ans = max(ans, last-first+1)
        return ans