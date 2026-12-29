# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def mirror(self, a: TreeNode, b:TreeNode):
        if a is None and b is None: return True
        if a is None or b is None: return False

        if a.val != b.val: return False

        return self.mirror(a.left, b.right) and self.mirror(a.right, b.left)

    def isSymmetric(self, root: TreeNode | None) -> bool:
        # we are starting with the subtrees only
        return self.mirror(root.left, root.right)