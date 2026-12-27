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

INT_MAX = float("inf")

# ================= STUDENT FUNCTION =================
def min_tree(node):
    if node is None:
        return INT_MAX      ## for null tree python never reaches the next two lines so we have to keep the check on the print at line 52
    ans = min(min_tree(node.left), node.val, min_tree(node.right))
    return ans
# ====================================================

data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr]); ptr += 1
nodes = [data[ptr + i] for i in range(n)]

root = buildTree(nodes)
ans = min_tree(root)
print(0 if ans == INT_MAX else ans)