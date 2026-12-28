import sys
from collections import deque


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def buildTree(nodes):
    if not nodes or nodes[0] == "null":
        return None

    root = TreeNode(int(nodes[0]))
    q = deque([root])

    i = 1
    while q and i < len(nodes):
        cur = q.popleft()

        if nodes[i] != "null":
            cur.left = TreeNode(int(nodes[i]))
            q.append(cur.left)
        i += 1

        if i < len(nodes) and nodes[i] != "null":
            cur.right = TreeNode(int(nodes[i]))
            q.append(cur.right)
        i += 1

    return root


# ================= STUDENT FUNCTION =================
def search(node, target):
    if node is None:
        return False

    return node.val == target or search(node.left, target) or search(node.right, target)    

# ====================================================

data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr]); ptr += 1
nodes = [data[ptr + i] for i in range(n)]
target = int(data[ptr+n])
root = buildTree(nodes)
print("true" if search(root, target) else "false")