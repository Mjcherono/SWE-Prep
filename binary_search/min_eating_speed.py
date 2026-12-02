# "Binary search on the answer".
# Piles of bananas; eat at k bananas an hour (one pile at a time, a part-hour counts
# as a full hour). What's the slowest k that finishes everything within h hours?
def min_eating_speed(piles, h):

    # Hours needed at speed k: each pile takes pile/k hours, rounded up
    def hours_needed(k):
        return sum((p + k - 1) // k for p in piles)   # (p + k - 1) // k rounds up

    # The answer is somewhere between 1 and the biggest pile
    lo, hi = 1, max(piles)

    while lo < hi:
        mid = (lo + hi) // 2

        # Fast enough: try slower (mid might still be the answer, so keep it)
        if hours_needed(mid) <= h:
            hi = mid
        # Too slow: must go faster
        else:
            lo = mid + 1

    return lo


print(min_eating_speed([3, 6, 7, 11], 8))         # 4
print(min_eating_speed([30, 11, 23, 4, 20], 5))   # 30
print(min_eating_speed([30, 11, 23, 4, 20], 6))   # 23
