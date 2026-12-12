# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parent = {}
        def buildParent(root, par):
            if not root: return
            parent[root] = par
            buildParent(root.left, root)
            buildParent(root.right, root)
        buildParent(root, None)
        queue = deque([target])
        visited = {target}
        dist = 0
        while queue:
            size = len(queue)
            if dist == k: break
            for _ in range(size):
                curr = queue.popleft()
                if curr.left and curr.left not in visited:
                    queue.append(curr.left)
                    visited.add(curr.left)
                if curr.right and curr.right not in visited:
                    queue.append(curr.right)
                    visited.add(curr.right)
                if parent[curr]!=None and parent[curr] not in visited:
                    queue.append(parent[curr])
                    visited.add(parent[curr])
            dist+=1
        return [node.val for node in queue]