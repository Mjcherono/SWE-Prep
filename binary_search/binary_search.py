# Position of target in a sorted list, or -1. Halves the search area each step: O(log n).
def binary_search(nums, target):
    # Search between lo and hi (both included)
    lo, hi = 0, len(nums) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        # Found it
        if nums[mid] == target:
            return mid
        # Target is bigger: it can only be to the right of mid
        elif nums[mid] < target:
            lo = mid + 1
        # Target is smaller: it can only be to the left of mid
        else:
            hi = mid - 1

    # Search area is empty: not there
    return -1


# First position where nums[i] >= target (len(nums) if none). The building block
# for "first and last position" and many other binary search questions.
def lower_bound(nums, target):
    lo, hi = 0, len(nums)   # hi = len(nums) means "after the end"

    while lo < hi:
        mid = (lo + hi) // 2
        # mid is too small: the answer is to its right
        if nums[mid] < target:
            lo = mid + 1
        # mid could be the answer: keep it in range
        else:
            hi = mid

    return lo


# First and last position of target in a sorted list, or [-1, -1]
def first_and_last(nums, target):
    first = lower_bound(nums, target)

    # target isn't in the list
    if first == len(nums) or nums[first] != target:
        return [-1, -1]

    # The last copy sits just before the first number bigger than target
    last = lower_bound(nums, target + 1) - 1
    return [first, last]


print(binary_search([1, 3, 5, 7, 9], 7))       # 3
print(binary_search([1, 3, 5, 7, 9], 4))       # -1
print(first_and_last([5, 7, 7, 8, 8, 10], 8))  # [3, 4]
print(first_and_last([5, 7, 7, 8, 8, 10], 6))  # [-1, -1]
