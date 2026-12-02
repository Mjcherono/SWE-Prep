# For each query (l, r): is a[l..r] a "mountain"?
# Mountain = goes up (or stays level), then goes down (or stays level). Never down then up.
# e.g. 2 3 3 5 4 1 is a mountain; 5 2 4 is not (down then up).
def process_queries(a, queries):
    n = len(a)
    if n == 0:
        return [False] * len(queries)

    # left[i] = where the "only going down" stretch ending at i begins.
    # From left[i] to i, the numbers never go up.
    left = [0] * n
    last_up = 0
    for i in range(1, n):
        if a[i] > a[i - 1]:          # went up here, so a downhill stretch starts again
            last_up = i
        left[i] = last_up

    # right[i] = where the "only going up" stretch starting at i ends.
    # From i to right[i], the numbers never go down.
    right = [n - 1] * n
    last_down = n - 1
    for i in range(n - 2, -1, -1):
        if a[i] > a[i + 1]:          # goes down after i, so an uphill stretch ends here
            last_down = i
        right[i] = last_down

    # Climb from l as far as right[l]; descend into r from left[r].
    # If the climb reaches the start of the descent, it's one mountain.
    return [right[l] >= left[r] for l, r in queries]


a = [2, 3, 2, 4, 4, 6, 3, 2]
queries = [(0, 2), (1, 3), (2, 7)]
print(process_queries(a, queries))   # [True, False, True]
# 2 3 2         up, down           -> mountain
# 3 2 4         down, up           -> not a mountain
# 2 4 4 6 3 2   up, level, up, down -> mountain
