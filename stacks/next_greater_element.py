# For each number, find the first bigger number to its right (-1 if none).
#   [2, 1, 2, 4, 3] -> [4, 2, 4, -1, -1]
def next_greater(nums):
    # Start by assuming nobody has a bigger number to the right
    result = [-1] * len(nums)

    # Positions still waiting for a bigger number. Their values only go DOWN
    # from bottom to top, which is why it's called a "monotonic stack".
    stack = []

    for i, x in enumerate(nums):
        # x is the answer for every waiting number smaller than it
        while stack and nums[stack[-1]] < x:
            result[stack.pop()] = x

        # Now x waits for its own bigger number
        stack.append(i)

    return result


print(next_greater([2, 1, 2, 4, 3]))   # [4, 2, 4, -1, -1]
print(next_greater([5, 4, 3]))         # [-1, -1, -1]
print(next_greater([1, 2, 3]))         # [2, 3, -1]
