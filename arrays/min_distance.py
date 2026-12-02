# Smallest gap (in positions) between an x and a y in the list, or -1 if there isn't one
def min_distance(a, x, y):
    ans = float("inf")   # no gap found yet
    prev = -1            # position of the last x or y seen

    for i in range(len(a)):
        if a[i] == x or a[i] == y:
            # If the last one we saw was the OTHER value, measure the gap
            if prev != -1 and a[prev] != a[i]:
                ans = min(ans, i - prev)
            prev = i     # this is now the latest x or y

    return -1 if ans == float("inf") else ans


print(min_distance([1, 2, 3, 2], 1, 2))            # 1  (positions 0 and 1)
print(min_distance([86, 39, 90, 67, 84, 66, 62], 42, 12))   # -1 (neither is there)
print(min_distance([3, 5, 4, 2, 6, 5, 6, 6, 5, 4, 8, 3], 3, 6))   # 4  (positions 0 and 4)
