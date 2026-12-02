from tree_node import build_tree


# How many levels deep the tree goes (the longest path from the root down to a leaf)
def max_depth(root):
    # Empty tree has depth 0
    if root is None:
        return 0

    # This node is 1 level, plus whichever side goes deeper
    return 1 + max(max_depth(root.left), max_depth(root.right))


print(max_depth(build_tree([3, 9, 20, None, None, 15, 7])))   # 3
print(max_depth(build_tree([1, None, 2])))                    # 2
print(max_depth(build_tree([])))                              # 0
