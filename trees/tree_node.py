from collections import deque


# Shared helpers for the tree problems in this folder.


# A node in a binary tree: a value and up to two children
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


# Build a tree from a list in level order (row by row), with None for a missing child.
#   [3, 9, 20, None, None, 15, 7]  ->       3
#                                          / \
#                                         9   20
#                                            /  \
#                                           15   7
def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])   # nodes still waiting for their children
    i = 1

    # Give each waiting node its left child, then its right child, from the list
    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


# Find the node holding a value (used by the tests)
def find(root, val):
    if root is None or root.val == val:
        return root
    return find(root.left, val) or find(root.right, val)
