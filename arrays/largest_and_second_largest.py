# Return the largest and second largest DISTINCT numbers, in one pass.
# -1 means "not found" (assumes all numbers are positive, as in the original problem).
def largest_and_second_largest(arr):
    max1 = -1   # largest so far
    max2 = -1   # second largest so far

    for x in arr:
        if x > max1:
            # New largest: the old largest drops to second
            max2 = max1
            max1 = x
        elif max2 < x < max1:
            # Between the two: new second largest (equal to max1 is skipped)
            max2 = x

    return max1, max2


print(largest_and_second_largest([2, 1, 2]))          # (2, 1)
print(largest_and_second_largest([3, 9, 7, 9, 4]))    # (9, 7)
print(largest_and_second_largest([5, 5, 5]))          # (5, -1)  no second distinct value
print(largest_and_second_largest([8]))                # (8, -1)
