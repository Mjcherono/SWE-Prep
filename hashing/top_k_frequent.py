import heapq


# Return the k numbers that appear most often
def top_k_frequent(nums, k):
    # Count how many times each number appears (hash map: number -> count)
    count = {}
    for n in nums:
        count[n] = count.get(n, 0) + 1   # start at 0 if unseen, then add 1

    # Pick the k numbers with the highest counts.
    # Looping over a dict gives its keys (the numbers); key=count.get ranks each by its count.
    return heapq.nlargest(k, count, key=count.get)


print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))   # [1, 2]
