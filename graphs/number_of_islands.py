# Grid of "1" (land) and "0" (water). Count the islands: groups of land
# joined up, down, left or right (not diagonally).
def num_islands(grid):
    # Empty grid: no islands
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    seen = set()   # land cells already counted as part of an island

    # Depth-first search: mark this cell and every land cell joined to it.
    # Uses a stack instead of recursion, so big islands can't hit Python's recursion limit.
    def sink(r, c):
        stack = [(r, c)]
        seen.add((r, c))
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= nr < rows and 0 <= nc < cols
                        and grid[nr][nc] == "1" and (nr, nc) not in seen):
                    seen.add((nr, nc))
                    stack.append((nr, nc))

    # Every unvisited land cell starts a new island
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                count += 1
                sink(r, c)

    return count


print(num_islands([
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]))   # 3
print(num_islands([["1", "0", "1"]]))   # 2
print(num_islands([["0"]]))             # 0
