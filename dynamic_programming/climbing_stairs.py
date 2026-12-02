from functools import cache


# You can climb 1 or 2 steps at a time. How many different ways to reach step n?
#
# Dynamic programming = break the problem into smaller versions of itself,
# and remember each answer so it's only worked out once.
# To reach step n, your last move was either from step n-1 or from step n-2, so:
#     ways(n) = ways(n-1) + ways(n-2)


# Version 1: top-down. Write the rule as recursion and let @cache remember answers.
@cache
def ways_top_down(n):
    # Step 0 or 1: only one way (do nothing, or one single step)
    if n <= 1:
        return 1
    # Last move came from one step below or two steps below
    return ways_top_down(n - 1) + ways_top_down(n - 2)


# Version 2: bottom-up. Build from the smallest step upwards.
# Only the last two answers are ever needed, so keep just two variables.
def ways(n):
    # prev2 = ways to reach the step two below, prev1 = ways to reach the step one below
    prev2, prev1 = 1, 1

    # Each new step = the sum of the two before it
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2

    return prev1


print(ways(2))            # 2   (1+1, 2)
print(ways(3))            # 3   (1+1+1, 1+2, 2+1)
print(ways(5))            # 8
print(ways_top_down(5))   # 8
