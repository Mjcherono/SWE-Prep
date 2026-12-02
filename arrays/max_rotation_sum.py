# Try every rotation of the list and return the biggest value of
#   0*arr[0] + 1*arr[1] + 2*arr[2] + ... + (n-1)*arr[n-1]
def max_rotation_sum(arr):
    n = len(arr)
    total = sum(arr)

    # Score of the list as it is (no rotation)
    curr = sum(i * x for i, x in enumerate(arr))
    best = curr

    # Rotate left one step at a time, updating the score instead of recalculating it:
    #   the front item (weight 0) moves to the back and gains weight n-1,
    #   every other item moves forward one place and loses 1 weight each.
    for i in range(1, n):
        front = arr[i - 1]
        curr = curr + front * (n - 1) - (total - front)
        best = max(best, curr)

    return best


# Slow but obvious: build each rotation and score it from scratch
def max_rotation_sum_slow(arr):
    n = len(arr)
    best = None
    for d in range(n):
        rotated = arr[d:] + arr[:d]
        score = sum(i * x for i, x in enumerate(rotated))
        best = score if best is None else max(best, score)
    return best


print(max_rotation_sum([8, 3, 1, 2]))        # 29  rotation [3, 1, 2, 8]: 0*3 + 1*1 + 2*2 + 3*8
print(max_rotation_sum([3, 2, 1]))           # 7   rotation [2, 1, 3]: 0*2 + 1*1 + 2*3
print(max_rotation_sum_slow([3, 2, 1]))      # 7
