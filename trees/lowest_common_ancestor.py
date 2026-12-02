from tree_node import build_tree, find


# Lowest common ancestor: the deepest node that has both p and q below it
# (a node counts as being below itself).
def lowest_common_ancestor(root, p, q):
    # Fell off the tree, or found one of the two: report it upwards
    if root is None or root is p or root is q:
        return root

    # Look for p and q on each side
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    # One on each side: this node is where their paths split, so it's the answer
    if left and right:
        return root

    # Both on one side (or only one found so far): pass that side's result up
    return left or right


# Simpler version for a binary SEARCH tree: values tell you which way to go
def lowest_common_ancestor_bst(root, p, q):
    node = root
    while node:
        # Both smaller: the answer is on the left
        if p.val < node.val and q.val < node.val:
            node = node.left
        # Both bigger: the answer is on the right
        elif p.val > node.val and q.val > node.val:
            node = node.right
        # They split here (or one of them is this node): found it
        else:
            return node


#            3
#          /   \
#         5     1
#        / \   / \
#       6   2 0   8
#          / \
#         7   4
root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
print(lowest_common_ancestor(root, find(root, 5), find(root, 1)).val)   # 3
print(lowest_common_ancestor(root, find(root, 5), find(root, 4)).val)   # 5 (5 is above 4)
print(lowest_common_ancestor(root, find(root, 7), find(root, 6)).val)   # 5

#        6
#       / \
#      2   8
#     / \ / \
#    0  4 7  9
bst = build_tree([6, 2, 8, 0, 4, 7, 9])
print(lowest_common_ancestor_bst(bst, find(bst, 2), find(bst, 8)).val)   # 6
print(lowest_common_ancestor_bst(bst, find(bst, 0), find(bst, 4)).val)   # 2
