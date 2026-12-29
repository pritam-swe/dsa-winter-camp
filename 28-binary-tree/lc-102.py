# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None:
            return
        ans = []
        q = deque([root])   ## init with the root
        while q:
            n = len(q)
            level = []
            for _ in range(n):
                curr = q.popleft()
                level.append(curr.val)

                if curr.left is not None:
                    q.append(curr.left)
                if curr.right is not None:
                    q.append(curr.right)
            ans.append(level)
        return ans




        

        