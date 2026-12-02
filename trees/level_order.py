from collections import deque

from tree_node import build_tree


# Visit the tree row by row (breadth-first search). Returns a list per row.
def level_order(root):
    # Empty tree: no rows
    if root is None:
        return []

    rows = []
    queue = deque([root])   # nodes waiting to be visited, in order

    while queue:
        # Everything in the queue right now is exactly one row
        row = []
        for _ in range(len(queue)):
            node = queue.popleft()
            row.append(node.val)

            # Children join the back of the queue: they belong to the next row
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        rows.append(row)

    return rows


#        3
#       / \
#      9   20
#         /  \
#        15   7
print(level_order(build_tree([3, 9, 20, None, None, 15, 7])))   # [[3], [9, 20], [15, 7]]
print(level_order(build_tree([1])))                             # [[1]]
print(level_order(build_tree([])))                              # []
