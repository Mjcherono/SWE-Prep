# Prefix sums: prefix[i] = total of the first i numbers.
# Then the total of any slice nums[l..r] is prefix[r + 1] - prefix[l], in O(1).


# Build the prefix list once: O(n)
def build_prefix(nums):
    prefix = [0]   # total of the first 0 numbers
    for x in nums:
        prefix.append(prefix[-1] + x)
    return prefix


# Total of nums[l..r] (both included) using the prefix list: O(1) per question
def range_sum(prefix, l, r):
    return prefix[r + 1] - prefix[l]


# How many slices (next to each other) add up to exactly k? Works with negative numbers too.
#
# A slice ending here adds to k when (total so far) - (an earlier total) == k,
# i.e. an earlier total equal to (total so far - k). Count earlier totals in a hash map.
def subarray_sum_count(nums, k):
    seen = {0: 1}   # the empty start: total 0 has been seen once
    total = 0
    count = 0

    for x in nums:
        total += x

        # Every earlier point with total (total - k) starts a slice that adds to k
        count += seen.get(total - k, 0)

        # Record this total for later slices
        seen[total] = seen.get(total, 0) + 1

    return count


p = build_prefix([2, 4, 1, 5, 3])
print(range_sum(p, 1, 3))   # 10  (4 + 1 + 5)
print(range_sum(p, 0, 4))   # 15  everything

print(subarray_sum_count([1, 1, 1], 2))      # 2   [1,1] twice
print(subarray_sum_count([1, 2, 3], 3))      # 2   [1,2] and [3]
print(subarray_sum_count([1, -1, 0], 0))     # 3   [1,-1], [0], [1,-1,0]
