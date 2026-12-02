from collections import deque


# Grid of 0 (open) and 1 (wall). Fewest steps from the top-left to the bottom-right,
# moving up, down, left or right. -1 if there's no way through.
#
# BFS (breadth-first search) finds the shortest path when every step costs the same:
# it explores everything 1 step away, then everything 2 steps away, and so on,
# so the first time it reaches the target is the shortest way there.
def shortest_path(grid):
    rows, cols = len(grid), len(grid[0])

    # Start or end blocked: no path
    if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
        return -1

    # Queue of (row, col, steps so far); start at the top-left
    queue = deque([(0, 0, 0)])
    seen = {(0, 0)}

    while queue:
        r, c, steps = queue.popleft()

        # Reached the bottom-right: BFS guarantees this is the fewest steps
        if (r, c) == (rows - 1, cols - 1):
            return steps

        # Try each open neighbour we haven't been to yet
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in seen:
                seen.add((nr, nc))   # mark when ADDED, so nothing joins the queue twice
                queue.append((nr, nc, steps + 1))

    # Queue empty without reaching the end: walled off
    return -1


print(shortest_path([
    [0, 0, 0],
    [1, 1, 0],
    [0, 0, 0],
]))   # 4  right, right, down, down
print(shortest_path([
    [0, 1],
    [1, 0],
]))   # -1
print(shortest_path([[0]]))   # 0
