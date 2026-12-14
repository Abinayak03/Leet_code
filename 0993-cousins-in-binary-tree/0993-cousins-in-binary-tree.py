# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCousins(self, root: TreeNode | None, x: int, y: int) -> bool:
        flag_x = False
        flag_y = False
        queue = deque([root])
        while queue:
            size = len(queue)
            for _ in range(size):
                curr = queue.popleft()
                if curr.left and curr.right:
                    if (curr.left.val == x and curr.right.val == y) or (curr.left.val == y and curr.right.val == x):
                        return False
                if curr.left:
                    queue.append(curr.left)
                    if curr.left.val == x:
                        flag_x = True
                    if curr.left.val == y:
                        flag_y = True
                if curr.right:
                    queue.append(curr.right)
                    if curr.right.val == x:
                        flag_x = True
                    if curr.right.val == y:
                        flag_y = True
            if flag_x and flag_y:
                return True
            if flag_x or flag_y:
                return False
        return False
