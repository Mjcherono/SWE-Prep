# A sorted list (no repeats) has been rotated, e.g. [4, 5, 6, 7, 0, 1, 2].
# Find target's position in O(log n), or -1.
def search_rotated(nums, target):
    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        # Found it
        if nums[mid] == target:
            return mid

        # One half is always properly sorted. Is it the left half?
        if nums[lo] <= nums[mid]:
            # Target is inside the sorted left half: search there
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            # Otherwise it must be on the right
            else:
                lo = mid + 1

        # Otherwise the right half is sorted
        else:
            # Target is inside the sorted right half: search there
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            # Otherwise it must be on the left
            else:
                hi = mid - 1

    return -1


print(search_rotated([4, 5, 6, 7, 0, 1, 2], 0))   # 4
print(search_rotated([4, 5, 6, 7, 0, 1, 2], 3))   # -1
print(search_rotated([1], 1))                     # 0
