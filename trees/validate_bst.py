from tree_node import build_tree


# Is this a binary search tree?
# Rule: EVERYTHING in a node's left side is smaller, EVERYTHING in its right side is bigger.
def is_valid_bst(root):

    # Each node must sit strictly between a lower and an upper limit
    def check(node, low, high):
        # Empty side: nothing can break the rule
        if node is None:
            return True

        # This node is outside the limits it inherited from above
        if not (low < node.val < high):
            return False

        # Going left: everything must be smaller than this node (new upper limit).
        # Going right: everything must be bigger than this node (new lower limit).
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    # The root can be anything
    return check(root, float("-inf"), float("inf"))


#        5
#       / \
#      3   8
#     / \ / \
#    2  4 7  9
print(is_valid_bst(build_tree([5, 3, 8, 2, 4, 7, 9])))   # True

#        5
#       / \
#      4   6
#         / \
#        3   7     <- 3 is in 5's RIGHT side but smaller than 5
print(is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])))   # False

print(is_valid_bst(build_tree([2, 2])))   # False (equal values aren't allowed)
