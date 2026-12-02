# Merge sort: split the list in half, sort each half, then merge the two sorted halves.
# Always O(n log n). Stable (equal items keep their order). Uses O(n) extra space.
def merge_sort(nums):
    # 0 or 1 items: already sorted
    if len(nums) <= 1:
        return nums

    # Split in half and sort each half (recursion)
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])

    # Merge: repeatedly take the smaller front item from the two halves
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:   # <= keeps equal items in their original order (stable)
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # One half is used up: the rest of the other half is already sorted
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


print(merge_sort([5, 2, 4, 6, 1, 3]))   # [1, 2, 3, 4, 5, 6]
print(merge_sort([3, 3, 1]))            # [1, 3, 3]
print(merge_sort([]))                   # []
