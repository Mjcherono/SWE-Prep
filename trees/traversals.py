from tree_node import build_tree


# Three ways to visit every node. They only differ in WHEN the node itself is recorded:
#   preorder:  node, left, right   (node first)
#   inorder:   left, node, right   (node in the middle)
#   postorder: left, right, node   (node last)


def preorder(root):
    # Empty tree: nothing to visit
    if root is None:
        return []
    # This node, then everything on the left, then everything on the right
    return [root.val] + preorder(root.left) + preorder(root.right)


def inorder(root):
    if root is None:
        return []
    # Everything on the left, then this node, then everything on the right
    return inorder(root.left) + [root.val] + inorder(root.right)


def postorder(root):
    if root is None:
        return []
    # Everything on the left, then everything on the right, then this node
    return postorder(root.left) + postorder(root.right) + [root.val]


# Inorder without recursion, using a stack (interviewers sometimes ask for this)
def inorder_iterative(root):
    result = []
    stack = []
    node = root

    while node is not None or stack:
        # Go as far left as possible, remembering the path on the stack
        while node is not None:
            stack.append(node)
            node = node.left

        # Visit the deepest unvisited node, then try its right side
        node = stack.pop()
        result.append(node.val)
        node = node.right

    return result


#        1
#       / \
#      2   3
#     / \
#    4   5
root = build_tree([1, 2, 3, 4, 5])
print(preorder(root))            # [1, 2, 4, 5, 3]
print(inorder(root))             # [4, 2, 5, 1, 3]
print(postorder(root))           # [4, 5, 2, 3, 1]
print(inorder_iterative(root))   # [4, 2, 5, 1, 3]
