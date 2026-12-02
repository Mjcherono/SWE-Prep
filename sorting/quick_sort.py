import random


# Quick sort: pick a pivot, put smaller items on its left and bigger on its right,
# then sort each side. O(n log n) on average, in place (no extra list).
# A random pivot avoids the O(n^2) worst case on already-sorted input.


# Simple version (easy to explain, but builds new lists)
def quick_sort_simple(nums):
    # 0 or 1 items: already sorted
    if len(nums) <= 1:
        return nums

    # Split around a random pivot into smaller, equal and bigger
    pivot = random.choice(nums)
    smaller = [x for x in nums if x < pivot]
    equal = [x for x in nums if x == pivot]
    bigger = [x for x in nums if x > pivot]

    # Sort the two sides and join them with the pivot(s) in the middle
    return quick_sort_simple(smaller) + equal + quick_sort_simple(bigger)


# In-place version (what interviewers usually want)
def quick_sort(nums, lo=0, hi=None):
    if hi is None:
        hi = len(nums) - 1

    # 0 or 1 items in this range: nothing to do
    if lo >= hi:
        return

    # Partition, then sort each side of the pivot's final position
    p = partition(nums, lo, hi)
    quick_sort(nums, lo, p - 1)
    quick_sort(nums, p + 1, hi)


# Put the pivot in its final sorted spot within nums[lo..hi] and return that spot
def partition(nums, lo, hi):
    # Move a random pivot to the end, out of the way
    r = random.randint(lo, hi)
    nums[r], nums[hi] = nums[hi], nums[r]
    pivot = nums[hi]

    # `store` is where the next item smaller than the pivot should go
    store = lo
    for i in range(lo, hi):
        if nums[i] < pivot:
            nums[i], nums[store] = nums[store], nums[i]
            store += 1

    # Everything before `store` is smaller: the pivot goes right after them
    nums[store], nums[hi] = nums[hi], nums[store]
    return store


a = [5, 2, 4, 6, 1, 3]
quick_sort(a)
print(a)                                 # [1, 2, 3, 4, 5, 6]
print(quick_sort_simple([3, 3, 1, 2]))   # [1, 2, 3, 3]
