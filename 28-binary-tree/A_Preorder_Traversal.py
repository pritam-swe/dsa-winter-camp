import sys
from collections import deque
sys.setrecursionlimit(10**7)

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


# ================= IMPLEMENT FUNCTION =================
def preorderTraversal(root):
    # write your code here
    ans = []
    def solve(node: TreeNode | None, ans: list[int]):
        if node is None:
            return
        ans.append(node.val)
        solve(node.left, ans)
        solve(node.right, ans)

    solve(root, ans)
    return ans
# ====================================================

data = sys.stdin.read().split()
ptr = 0
n = int(data[ptr]); ptr += 1
nodes = [data[ptr + i] for i in range(n)]

root = buildTree(nodes)
result = preorderTraversal(root)
print(" ".join(map(str, result)))