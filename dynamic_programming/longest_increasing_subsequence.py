import bisect


# Length of the longest run of numbers that keep going up, reading left to right.
# They don't have to be next to each other: [10, 9, 2, 5, 3, 7, 101, 18] -> 2, 3, 7, 18 = 4


# Version 1: O(n^2) dynamic programming (explain this one first in an interview)
def lis(nums):
    # longest[i] = longest increasing run that ENDS at nums[i]. On its own, every number is 1.
    longest = [1] * len(nums)

    # For each number, look at every earlier smaller number and extend its run
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                longest[i] = max(longest[i], longest[j] + 1)

    # The best run can end anywhere
    return max(longest, default=0)


# Version 2: O(n log n), the common follow-up
def lis_fast(nums):
    # tails[k] = the smallest possible last number of an increasing run of length k+1
    tails = []

    for x in nums:
        # Find the first tail >= x
        i = bisect.bisect_left(tails, x)

        # x is bigger than every tail: it makes a longer run
        if i == len(tails):
            tails.append(x)
        # Otherwise x becomes a smaller tail for a run of that length (better for later)
        else:
            tails[i] = x

    return len(tails)


print(lis([10, 9, 2, 5, 3, 7, 101, 18]))        # 4
print(lis_fast([10, 9, 2, 5, 3, 7, 101, 18]))   # 4
print(lis([7, 7, 7]))                           # 1  (must strictly go up)
print(lis([]))                                  # 0
