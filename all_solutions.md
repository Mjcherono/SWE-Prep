# SDE-Preparation: all solutions

One file per section, grouped by topic folder.

## arrays/convert_five.py

```python
# Simpler: treat the number as text and swap the characters
def convert_five_simple(n):
    return int(str(n).replace("0", "5"))



# Replace every 0 digit in n with 5, e.g. 1004 -> 1554
def convert_five(n):
    mul = 1    # place value of the current digit: 1, 10, 100...
    ans = 0

    while n > 0:
        # Take the last digit off n
        last = n % 10
        n //= 10

        # Swap a 0 for a 5, then put the digit back in its place
        if last == 0:
            last = 5
        ans = mul * last + ans

        mul *= 10   # next digit is one place further left

    return ans


for n in [1004, 121, 1000, 5]:
    print(n, convert_five(n), convert_five_simple(n))
# 1004 1554 1554
# 121  121  121
# 1000 1555 1555
# 5    5    5
```

## arrays/convert_to_wave.py

```python
# Rearrange a SORTED list into a wave, in place: big, small, big, small...
# i.e. arr[0] >= arr[1] <= arr[2] >= arr[3] <= ...
def convert_to_wave(arr):
    # Swap each pair: (0,1), (2,3), (4,5)... A lone last item stays put.
    for i in range(0, len(arr) - 1, 2):
        arr[i], arr[i + 1] = arr[i + 1], arr[i]


a = [1, 2, 3, 4, 5]
convert_to_wave(a)
print(a)   # [2, 1, 4, 3, 5]

b = [2, 4, 7, 8, 9, 10]
convert_to_wave(b)
print(b)   # [4, 2, 8, 7, 10, 9]
```

## arrays/largest_and_second_largest.py

```python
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
```

## arrays/max_path_sum.py

```python
# Two sorted lists. Walk from the start of either one to the end of either one,
# and you may switch lists only where they share a number.
# Return the biggest total you can collect.
def max_path_sum(a, b):
    result = 0
    sum_a = 0   # total in a since the last shared number
    sum_b = 0   # total in b since the last shared number
    i = j = 0

    # Walk both lists together, like merging them
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            sum_a += a[i]
            i += 1
        elif a[i] > b[j]:
            sum_b += b[j]
            j += 1
        else:
            # Shared number: a chance to switch. Keep the better stretch so far.
            result += max(sum_a, sum_b)
            sum_a = sum_b = 0

            # Add the shared number(s) once, not twice
            while i < len(a) and j < len(b) and a[i] == b[j]:
                result += a[i]
                i += 1
                j += 1

    # Whatever is left in either list after the last shared number
    sum_a += sum(a[i:])
    sum_b += sum(b[j:])
    result += max(sum_a, sum_b)

    return result


print(max_path_sum([2, 3, 7, 10, 12], [1, 5, 7, 8]))   # 35  = 1+5+7+10+12
print(max_path_sum([1, 2, 3], [3, 4, 5]))              # 15  = 1+2+3+4+5
print(max_path_sum([1, 2, 4], [3, 5, 6]))              # 14  no shared number: just b
```

## arrays/max_rotation_sum.py

```python
# Try every rotation of the list and return the biggest value of
#   0*arr[0] + 1*arr[1] + 2*arr[2] + ... + (n-1)*arr[n-1]
def max_rotation_sum(arr):
    n = len(arr)
    total = sum(arr)

    # Score of the list as it is (no rotation)
    curr = sum(i * x for i, x in enumerate(arr))
    best = curr

    # Rotate left one step at a time, updating the score instead of recalculating it:
    #   the front item (weight 0) moves to the back and gains weight n-1,
    #   every other item moves forward one place and loses 1 weight each.
    for i in range(1, n):
        front = arr[i - 1]
        curr = curr + front * (n - 1) - (total - front)
        best = max(best, curr)

    return best


# Slow but obvious: build each rotation and score it from scratch
def max_rotation_sum_slow(arr):
    n = len(arr)
    best = None
    for d in range(n):
        rotated = arr[d:] + arr[:d]
        score = sum(i * x for i, x in enumerate(rotated))
        best = score if best is None else max(best, score)
    return best


print(max_rotation_sum([8, 3, 1, 2]))        # 29  rotation [3, 1, 2, 8]: 0*3 + 1*1 + 2*2 + 3*8
print(max_rotation_sum([3, 2, 1]))           # 7   rotation [2, 1, 3]: 0*2 + 1*1 + 2*3
print(max_rotation_sum_slow([3, 2, 1]))      # 7
```

## arrays/min_distance.py

```python
# Smallest gap (in positions) between an x and a y in the list, or -1 if there isn't one
def min_distance(a, x, y):
    ans = float("inf")   # no gap found yet
    prev = -1            # position of the last x or y seen

    for i in range(len(a)):
        if a[i] == x or a[i] == y:
            # If the last one we saw was the OTHER value, measure the gap
            if prev != -1 and a[prev] != a[i]:
                ans = min(ans, i - prev)
            prev = i     # this is now the latest x or y

    return -1 if ans == float("inf") else ans


print(min_distance([1, 2, 3, 2], 1, 2))            # 1  (positions 0 and 1)
print(min_distance([86, 39, 90, 67, 84, 66, 62], 42, 12))   # -1 (neither is there)
print(min_distance([3, 5, 4, 2, 6, 5, 6, 6, 5, 4, 8, 3], 3, 6))   # 4  (positions 0 and 4)
```

## arrays/mountain_subarray.py

```python
# For each query (l, r): is a[l..r] a "mountain"?
# Mountain = goes up (or stays level), then goes down (or stays level). Never down then up.
# e.g. 2 3 3 5 4 1 is a mountain; 5 2 4 is not (down then up).
def process_queries(a, queries):
    n = len(a)
    if n == 0:
        return [False] * len(queries)

    # left[i] = where the "only going down" stretch ending at i begins.
    # From left[i] to i, the numbers never go up.
    left = [0] * n
    last_up = 0
    for i in range(1, n):
        if a[i] > a[i - 1]:          # went up here, so a downhill stretch starts again
            last_up = i
        left[i] = last_up

    # right[i] = where the "only going up" stretch starting at i ends.
    # From i to right[i], the numbers never go down.
    right = [n - 1] * n
    last_down = n - 1
    for i in range(n - 2, -1, -1):
        if a[i] > a[i + 1]:          # goes down after i, so an uphill stretch ends here
            last_down = i
        right[i] = last_down

    # Climb from l as far as right[l]; descend into r from left[r].
    # If the climb reaches the start of the descent, it's one mountain.
    return [right[l] >= left[r] for l, r in queries]


a = [2, 3, 2, 4, 4, 6, 3, 2]
queries = [(0, 2), (1, 3), (2, 7)]
print(process_queries(a, queries))   # [True, False, True]
# 2 3 2         up, down           -> mountain
# 3 2 4         down, up           -> not a mountain
# 2 4 4 6 3 2   up, level, up, down -> mountain
```

## arrays/prefix_sums.py

```python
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
```

## arrays/rotate_array.py

```python
from math import gcd


# Rotate arr LEFT by d places, in place: [1,2,3,4,5], d=2 -> [3,4,5,1,2]
# "Juggling" method: no extra list needed.
def rotate_array(arr, d):
    n = len(arr)
    if n == 0:
        return
    d %= n   # rotating by n (or 2n...) changes nothing, so only the remainder matters

    # The items split into gcd(d, n) separate cycles; shift each cycle once
    for i in range(gcd(d, n)):
        temp = arr[i]     # hold the first item of this cycle
        j = i

        # Keep pulling the item d places ahead into the current gap
        while True:
            k = (j + d) % n          # d places ahead, wrapping round to the start
            if k == i:               # back where this cycle began
                break
            arr[j] = arr[k]
            j = k

        arr[j] = temp     # the held item fills the last gap


# Simpler: slicing builds a new list (uses extra memory)
def rotate_array_simple(arr, d):
    d %= len(arr)
    return arr[d:] + arr[:d]


a = [1, 2, 3, 4, 5]
rotate_array(a, 2)
print(a)                                          # [3, 4, 5, 1, 2]
print(rotate_array_simple([1, 2, 3, 4, 5], 2))    # [3, 4, 5, 1, 2]

b = [1, 2, 3, 4, 5, 6]
rotate_array(b, 2)
print(b)                                          # [3, 4, 5, 6, 1, 2]
```

## arrays/sorted_triplet.py

```python
# Find three numbers a[i] < a[j] < a[k] with i < j < k (left to right, strictly increasing).
# Return them as a list, or [] if there are none.
def find_3_numbers(arr):
    n = len(arr)

    # smaller[j] = position of a number LEFT of j that is smaller than arr[j], or -1
    smaller = [-1] * n
    min_idx = 0                      # position of the smallest number seen so far
    for j in range(1, n):
        if arr[j] <= arr[min_idx]:
            min_idx = j              # new smallest: nothing to its left is smaller
        else:
            smaller[j] = min_idx

    # larger[j] = position of a number RIGHT of j that is larger than arr[j], or -1
    larger = [-1] * n
    max_idx = n - 1                  # position of the largest number seen so far (from the right)
    for j in range(n - 2, -1, -1):
        if arr[j] >= arr[max_idx]:
            max_idx = j              # new largest: nothing to its right is larger
        else:
            larger[j] = max_idx

    # Any middle number with something smaller on its left AND larger on its right works
    for j in range(1, n - 1):
        if smaller[j] != -1 and larger[j] != -1:
            return [arr[smaller[j]], arr[j], arr[larger[j]]]

    return []


print(find_3_numbers([1, 2, 1, 1, 3]))    # [1, 2, 3]
print(find_3_numbers([1, 1, 3]))          # []  (1, 1 is not strictly increasing)
print(find_3_numbers([5, 4, 3, 2, 1]))    # []
print(find_3_numbers([12, 11, 10, 5, 6, 2, 30]))   # [5, 6, 30]
```

## arrays/third_largest.py

```python
# Simpler: sort and take the third from the end
def third_largest_simple(a):
    if len(a) < 3:
        return -1
    return sorted(a)[-3]


for a in [[2, 4, 1, 3, 5], [10, 2], [5, 5, 5], [1, 14, 2, 16, 10, 20]]:
    print(a, third_largest_simple(a))
# [2, 4, 1, 3, 5]          3  3
# [10, 2]                 -1 -1
# [5, 5, 5]                5  5
# [1, 14, 2, 16, 10, 20]  14 14
```

## backtracking/trace_words_grid.py

```python
def find_traceable_words(board, words):
    # Build a trie (prefix tree) from nested dicts.
    # Each key is a letter; "$" marks that a word ends here and stores it.
    trie = {}
    for word in set(words):              # set() drops duplicates
        node = trie
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = word

    rows, cols = len(board), len(board[0])
    found = []

    # Walk from cell (r, c), following the trie one letter at a time
    def dfs(r, c, parent):
        ch = board[r][c]
        node = parent[ch]

        # A word ends here: record it, and remove it so it isn't found twice
        if "$" in node:
            found.append(node.pop("$"))

        # Mark this cell as used, so the path can't come back to it
        board[r][c] = "#"

        # Try the 4 neighbours (no diagonals), but only if the trie has that next letter
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                dfs(nr, nc, node)

        # Undo the mark so other paths can use this cell (backtracking)
        board[r][c] = ch

        # Nothing left to find down this branch: cut it off so we never walk it again
        if not node:
            del parent[ch]

    # Start a walk from every cell whose letter begins some word
    for r in range(rows):
        for c in range(cols):
            if board[r][c] in trie:
                dfs(r, c, trie)

    return sorted(found)


board = [["c", "a", "t"],
         ["o", "r", "s"],
         ["d", "o", "g"]]
print(find_traceable_words(board, ["rats"]))                                       # ['rats']
print(find_traceable_words(board, ["dog", "cart", "star", "tat", "cod", "dog"]))   # ['cod', 'dog', 'star']
print(find_traceable_words([["a"]], ["aa", "a"]))                                  # ['a']
```

## binary_search/binary_search.py

```python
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
```

## binary_search/min_eating_speed.py

```python
# "Binary search on the answer".
# Piles of bananas; eat at k bananas an hour (one pile at a time, a part-hour counts
# as a full hour). What's the slowest k that finishes everything within h hours?
def min_eating_speed(piles, h):

    # Hours needed at speed k: each pile takes pile/k hours, rounded up
    def hours_needed(k):
        return sum((p + k - 1) // k for p in piles)   # (p + k - 1) // k rounds up

    # The answer is somewhere between 1 and the biggest pile
    lo, hi = 1, max(piles)

    while lo < hi:
        mid = (lo + hi) // 2

        # Fast enough: try slower (mid might still be the answer, so keep it)
        if hours_needed(mid) <= h:
            hi = mid
        # Too slow: must go faster
        else:
            lo = mid + 1

    return lo


print(min_eating_speed([3, 6, 7, 11], 8))         # 4
print(min_eating_speed([30, 11, 23, 4, 20], 5))   # 30
print(min_eating_speed([30, 11, 23, 4, 20], 6))   # 23
```

## binary_search/search_rotated_array.py

```python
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
```

## dynamic_programming/climbing_stairs.py

```python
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
```

## dynamic_programming/coin_change.py

```python
# Fewest coins needed to make amount (unlimited coins of each value), or -1 if impossible.
#
# Greedy ("always take the biggest coin") can fail: coins [1, 3, 4], amount 6
# greedy gives 4+1+1 = 3 coins, but 3+3 = 2 coins is better. So we try every coin.
#
#     fewest(a) = 1 + the smallest fewest(a - coin), over every coin that fits
def coin_change(coins, amount):
    # fewest[a] = fewest coins to make a. Start with "impossible" (infinity).
    fewest = [float("inf")] * (amount + 1)
    fewest[0] = 0   # making 0 needs no coins

    # Work out every amount from 1 upwards, using answers already found below it
    for a in range(1, amount + 1):
        for coin in coins:
            # Use this coin last: one coin + the best way to make the rest
            if coin <= a:
                fewest[a] = min(fewest[a], fewest[a - coin] + 1)

    # Still infinity means it can't be made
    return fewest[amount] if fewest[amount] != float("inf") else -1


print(coin_change([1, 2, 5], 11))   # 3   (5 + 5 + 1)
print(coin_change([1, 3, 4], 6))    # 2   (3 + 3), greedy would say 3
print(coin_change([2], 3))          # -1
print(coin_change([1], 0))          # 0
```

## dynamic_programming/house_robber.py

```python
# Houses in a row, each with some money. You can't take from two houses next to each other.
# What's the most you can take?
#
# At each house there are two choices:
#   - skip it:  keep the best total up to the previous house
#   - take it:  its money + the best total up to two houses back
#     best(i) = max(best(i-1), money[i] + best(i-2))
def rob(money):
    # best_two_back = best total up to two houses ago, best_one_back = up to the last house
    best_two_back, best_one_back = 0, 0

    for m in money:
        # Best of skipping this house or taking it
        best_here = max(best_one_back, m + best_two_back)

        # Move along one house
        best_two_back, best_one_back = best_one_back, best_here

    return best_one_back


print(rob([1, 2, 3, 1]))      # 4   houses 1 and 3: 1 + 3
print(rob([2, 7, 9, 3, 1]))   # 12  houses 1, 3, 5: 2 + 9 + 1
print(rob([]))                # 0
```

## dynamic_programming/longest_common_subsequence.py

```python
# Length of the longest sequence of letters found in both strings, in order
# (not necessarily next to each other): "abcde" and "ace" -> "ace" = 3
#
# Compare the strings letter by letter, filling in a table:
#   table[i][j] = answer for the first i letters of a and the first j letters of b
def lcs(a, b):
    # One extra row and column of zeros: an empty string shares nothing
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]

    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            # Same letter: it's part of the answer, so 1 + the answer without both letters
            if a[i - 1] == b[j - 1]:
                table[i][j] = table[i - 1][j - 1] + 1
            # Different: drop a letter from one string or the other, keep the better
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1])

    # Bottom-right corner = answer for the whole of both strings
    return table[len(a)][len(b)]


print(lcs("abcde", "ace"))   # 3  "ace"
print(lcs("abc", "abc"))     # 3
print(lcs("abc", "def"))     # 0
```

## dynamic_programming/longest_increasing_subsequence.py

```python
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
```

## graphs/course_schedule.py

```python
# n courses, and prerequisites like (a, b): you must take b before a.
# Can you finish every course? Only if the prerequisites don't form a loop.
#
# DFS with three colours finds loops:
#   WHITE = not visited yet, GREY = on the current path, BLACK = fully checked, no loop
# Reaching a GREY course again means we've gone round in a circle.
WHITE, GREY, BLACK = 0, 1, 2


def can_finish(n, prerequisites):
    # For each course, the courses it needs first
    needs = [[] for _ in range(n)]
    for a, b in prerequisites:
        needs[a].append(b)

    colour = [WHITE] * n

    # True if following prerequisites from this course leads to a loop
    def has_loop(course):
        # Back on the current path: a loop
        if colour[course] == GREY:
            return True
        # Already checked earlier: no loop from here
        if colour[course] == BLACK:
            return False

        # Explore everything this course needs, with it marked as "on the path"
        colour[course] = GREY
        for before in needs[course]:
            if has_loop(before):
                return True

        # Finished with no loop found
        colour[course] = BLACK
        return False

    # Check from every course (the graph might be in separate pieces)
    return not any(has_loop(c) for c in range(n))


print(can_finish(2, [(1, 0)]))                   # True   take 0, then 1
print(can_finish(2, [(1, 0), (0, 1)]))           # False  each needs the other
print(can_finish(4, [(1, 0), (2, 1), (3, 2)]))   # True   a chain
print(can_finish(3, [(0, 1), (1, 2), (2, 0)]))   # False  a 3-course loop
```

## graphs/dijkstra.py

```python
import heapq


# Shortest travel time from `start` to every node, when roads take different times.
# edges: (from, to, time). Returns {node: time}; nodes that can't be reached are left out.
#
# Dijkstra = BFS for roads of different lengths. Always continue from the closest
# unfinished node (a heap gives you that instantly). Times must not be negative.
def dijkstra(n, edges, start):
    # For each node, the roads leaving it: (neighbour, time)
    roads = [[] for _ in range(n)]
    for u, v, t in edges:
        roads[u].append((v, t))

    best = {}                 # final shortest time to each finished node
    heap = [(0, start)]       # (time so far, node), closest on top

    while heap:
        time, node = heapq.heappop(heap)

        # Already finished with a shorter time: this entry is out of date, skip it
        if node in best:
            continue

        # The first time a node comes off the heap, its time is the shortest possible
        best[node] = time

        # Offer each neighbour a route through this node
        for nxt, t in roads[node]:
            if nxt not in best:
                heapq.heappush(heap, (time + t, nxt))

    return best


# "Network delay time": how long until a signal from node 0 reaches every node?
def network_delay(n, edges, start):
    best = dijkstra(n, edges, start)
    # Some node can't be reached at all
    if len(best) < n:
        return -1
    # Everyone has it once the slowest node gets it
    return max(best.values())


edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
print(dijkstra(4, edges, 0))        # {0: 0, 2: 1, 1: 3, 3: 4}  0->2->1->3 beats 0->1->3
print(network_delay(4, edges, 0))   # 4
print(network_delay(3, [(0, 1, 1)], 0))   # -1  node 2 is unreachable
```

## graphs/min_time_all_tasks.py

```python
# Minimum time to finish every task, when tasks can run at the same time
# as long as their dependencies are done.
#   time[i]       = how long task i takes
#   dependencies  = list of (a, b) pairs: task a must finish before task b starts
def min_time(time, dependencies):
    # For each task, list the tasks it has to wait for
    needs = {task: [] for task in range(len(time))}
    for a, b in dependencies:
        needs[b].append(a)

    finish = {}   # remember answers so each task is only worked out once

    # A task finishes when its slowest dependency finishes, plus its own time
    def finish_time(task):
        if task not in finish:
            start = max((finish_time(d) for d in needs[task]), default=0)
            finish[task] = start + time[task]
        return finish[task]

    # Everything is done when the last task finishes
    return max(finish_time(task) for task in range(len(time)))


# Test 1: 0 and 1 run together; 2 needs both; 3 needs 2
#   0 (3) ─┐
#          ├─> 2 (2) ─> 3 (4)
#   1 (5) ─┘
# Longest chain: 1 -> 2 -> 3 = 5 + 2 + 4 = 11
print(min_time([3, 5, 2, 4], [(0, 2), (1, 2), (2, 3)]))   # 11

# Test 2: no dependencies, everything runs at once, so the longest task decides
print(min_time([4, 9, 2], []))                            # 9

# Test 3: a straight chain, so the times add up
print(min_time([1, 2, 3], [(0, 1), (1, 2)]))              # 6
```

## graphs/number_of_islands.py

```python
# Grid of "1" (land) and "0" (water). Count the islands: groups of land
# joined up, down, left or right (not diagonally).
def num_islands(grid):
    # Empty grid: no islands
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    seen = set()   # land cells already counted as part of an island

    # Depth-first search: mark this cell and every land cell joined to it.
    # Uses a stack instead of recursion, so big islands can't hit Python's recursion limit.
    def sink(r, c):
        stack = [(r, c)]
        seen.add((r, c))
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= nr < rows and 0 <= nc < cols
                        and grid[nr][nc] == "1" and (nr, nc) not in seen):
                    seen.add((nr, nc))
                    stack.append((nr, nc))

    # Every unvisited land cell starts a new island
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                count += 1
                sink(r, c)

    return count


print(num_islands([
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]))   # 3
print(num_islands([["1", "0", "1"]]))   # 2
print(num_islands([["0"]]))             # 0
```

## graphs/shortest_path_grid.py

```python
from collections import deque


# Grid of 0 (open) and 1 (wall). Fewest steps from the top-left to the bottom-right,
# moving up, down, left or right. -1 if there's no way through.
#
# BFS (breadth-first search) finds the shortest path when every step costs the same:
# it explores everything 1 step away, then everything 2 steps away, and so on,
# so the first time it reaches the target is the shortest way there.
def shortest_path(grid):
    rows, cols = len(grid), len(grid[0])

    # Start or end blocked: no path
    if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
        return -1

    # Queue of (row, col, steps so far); start at the top-left
    queue = deque([(0, 0, 0)])
    seen = {(0, 0)}

    while queue:
        r, c, steps = queue.popleft()

        # Reached the bottom-right: BFS guarantees this is the fewest steps
        if (r, c) == (rows - 1, cols - 1):
            return steps

        # Try each open neighbour we haven't been to yet
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in seen:
                seen.add((nr, nc))   # mark when ADDED, so nothing joins the queue twice
                queue.append((nr, nc, steps + 1))

    # Queue empty without reaching the end: walled off
    return -1


print(shortest_path([
    [0, 0, 0],
    [1, 1, 0],
    [0, 0, 0],
]))   # 4  right, right, down, down
print(shortest_path([
    [0, 1],
    [1, 0],
]))   # -1
print(shortest_path([[0]]))   # 0
```

## graphs/union_find.py

```python
# Union-find (also called disjoint set): keeps track of which items are in the same group,
# and merges groups almost instantly.


# How many separate groups are there, given n items and links (a, b) between them?
def count_groups(n, links):
    # Each item starts as its own group, pointing to itself as the group's leader
    parent = list(range(n))

    # Follow the pointers up to the group's leader
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]   # path halving: skip a level, so later finds are faster
            x = parent[x]
        return x

    groups = n

    # Each link joins two groups, unless they're already the same group
    for a, b in links:
        leader_a, leader_b = find(a), find(b)
        if leader_a != leader_b:
            parent[leader_a] = leader_b   # one leader now points to the other
            groups -= 1

    return groups


# The first link that joins two items ALREADY in the same group (it closes a loop)
def redundant_link(n, links):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in links:
        leader_a, leader_b = find(a), find(b)
        # Same leader: a and b were already connected, so this link is extra
        if leader_a == leader_b:
            return (a, b)
        parent[leader_a] = leader_b

    return None


print(count_groups(5, [(0, 1), (1, 2), (3, 4)]))          # 2  {0,1,2} and {3,4}
print(count_groups(4, []))                                 # 4  nobody linked
print(redundant_link(4, [(0, 1), (1, 2), (2, 3), (3, 1)])) # (3, 1)  1-2-3 was already joined
```

## greedy/max_meetings.py

```python
# One meeting room. Pick as many meetings as possible with no overlaps.
# Returns the meeting numbers chosen (numbered from 1), in the order they happen.
def max_meetings(start, end):
    # Pair each meeting's times with its number: (start, end, number)
    meetings = [(start[i], end[i], i + 1) for i in range(len(start))]

    # Greedy rule: always take the meeting that FINISHES first
    meetings.sort(key=lambda m: m[1])

    chosen = []
    room_free_at = -1   # the room is free from the start

    # Take each meeting that starts once the room is free
    for s, e, number in meetings:
        if s >= room_free_at:
            chosen.append(number)
            room_free_at = e

    return chosen


print(max_meetings([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]))   # [1, 2, 4, 5]
```

## greedy/max_meetings_k_rooms.py

```python
import bisect


# k rooms. Fit in as many meetings as possible (no overlaps within a room).
# Returns how many meetings fit.
def max_meetings_k_rooms(start, end, k):
    # Same rule as one room: look at meetings in order of END time
    meetings = sorted(zip(start, end), key=lambda m: m[1])

    # When each room becomes free, kept in sorted order. All rooms start free.
    free_at = [float("-inf")] * k

    count = 0

    # Go through the meetings one by one
    for s, e in meetings:

        # Find the room that became free most recently, but still in time for this meeting.
        # bisect_right finds where s would go; the room just before that spot is the one we want.
        i = bisect.bisect_right(free_at, s) - 1

        # No room is free in time: skip this meeting
        if i < 0:
            continue

        # Book that room until this meeting ends (keep the list sorted)
        free_at.pop(i)
        bisect.insort(free_at, e)
        count += 1

    return count


# Tests
print(max_meetings_k_rooms([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9], 1))   # 4  (same as one room)
print(max_meetings_k_rooms([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9], 2))   # 5  (all 6 would need 3 rooms)
print(max_meetings_k_rooms([1, 2, 3], [10, 4, 5], 2))                    # 2
```

## greedy/merge_intervals.py

```python
# Merge overlapping intervals: [[1,3],[2,6],[8,10]] -> [[1,6],[8,10]]
def merge_intervals(intervals):
    # Sort by start, so overlapping intervals end up next to each other
    intervals = sorted(intervals)
    merged = []

    for start, end in intervals:
        # Overlaps the last merged interval (touching counts too): stretch its end
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        # No overlap: start a new merged interval
        else:
            merged.append([start, end])

    return merged


print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))   # [[1, 6], [8, 10], [15, 18]]
print(merge_intervals([[1, 4], [4, 5]]))                      # [[1, 5]]  touching
print(merge_intervals([[1, 10], [2, 3]]))                     # [[1, 10]] one inside the other
```

## hashing/find_duplicates.py

```python
# Every value is between 0 and n-1 (n = length of the list).
# Return the values that appear more than once, smallest first, or [-1] if none do.
def find_duplicates(a):
    n = len(a)

    # cnt[v] = how many times value v appears. Values are 0..n-1, so a list of size n fits.
    cnt = [0] * n
    for x in a:
        cnt[x] += 1

    # Walking cnt from 0 upwards gives the duplicates already in sorted order
    res = [v for v in range(n) if cnt[v] > 1]

    return res if res else [-1]


# For any values (not just 0..n-1): count with a dict instead of a list
def find_duplicates_any(a):
    cnt = {}
    for x in a:
        cnt[x] = cnt.get(x, 0) + 1
    res = sorted(v for v in cnt if cnt[v] > 1)
    return res if res else [-1]


print(find_duplicates([0, 3, 1, 2]))          # [-1]
print(find_duplicates([2, 3, 1, 2, 3]))       # [2, 3]
print(find_duplicates_any([100, 7, 100, -4, 7, 7]))   # [7, 100]
```

## hashing/first_unique.py

```python
# Return the first character that appears exactly once, or None if there isn't one
def first_unique(s):
    # Pass 1: count how many times each character appears
    count = {}
    for i in s:
        count[i] = count.get(i, 0) + 1   # start at 0 if unseen, then add 1

    # Pass 2: go through the string in order and return the first with a count of 1
    for i in s:
        if count[i] == 1:
            return i

    # Every character repeats
    return None


print(first_unique("leetcode"))      # l
print(first_unique("loveleetcode"))  # v
print(first_unique("aabb"))          # None
```

## hashing/remove_duplicates.py

```python
# Remove repeats, keeping the first time each number appears, in the original order
def remove_duplicates(arr):
    seen = set()    # numbers already kept (checking "in seen" is instant)
    unique = []

    for x in arr:
        if x not in seen:
            seen.add(x)
            unique.append(x)

    return unique


# Simpler: a dict keeps keys in the order they were first added, and drops repeats
def remove_duplicates_simple(arr):
    return list(dict.fromkeys(arr))


print(remove_duplicates([1, 2, 3, 1, 4, 2]))          # [1, 2, 3, 4]
print(remove_duplicates_simple([1, 2, 3, 1, 4, 2]))   # [1, 2, 3, 4]
print(remove_duplicates([5, 5, 5]))                   # [5]
print(remove_duplicates([]))                          # []
```

## hashing/top_k_frequent.py

```python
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
```

## hashing/top_k_urls_from_logs.py

```python
import heapq


# Top K most requested URLs from edge log lines, like "2026-12-01T20:00:01 GET /live/seg42.ts 200".
# Counter (hash map) + a min-heap that never holds more than k items: O(n log k).
def top_k_urls(log_lines, k):
    # Count requests per URL (the 3rd field of each line)
    count = {}
    for line in log_lines:
        url = line.split()[2]
        count[url] = count.get(url, 0) + 1

    # Keep the k busiest URLs seen so far in a min-heap: the least busy of them is on top
    heap = []
    for url, c in count.items():
        heapq.heappush(heap, (c, url))
        # More than k: throw out the least busy, so only the top k remain
        if len(heap) > k:
            heapq.heappop(heap)

    # Busiest first
    return [url for c, url in sorted(heap, reverse=True)]


logs = [
    "2026-12-01T20:00:01 GET /live/seg42.ts 200",
    "2026-12-01T20:00:01 GET /live/seg42.ts 200",
    "2026-12-01T20:00:02 GET /live/index.m3u8 200",
    "2026-12-01T20:00:02 GET /live/seg42.ts 200",
    "2026-12-01T20:00:03 GET /live/index.m3u8 200",
    "2026-12-01T20:00:03 GET /img/logo.png 200",
]
print(top_k_urls(logs, 2))   # ['/live/seg42.ts', '/live/index.m3u8']
```

## hashing/two_sum.py

```python
# Return the positions of the two numbers that add up to target
def sum_two(nums, target):
    # Hash map of numbers already seen: number -> its position
    num_index = {}

    # enumerate gives the position (i) and the number together
    for i, num in enumerate(nums):
        # The partner this number needs to reach the target
        complement = target - num

        # Seen the partner already? Then we have our pair
        if complement in num_index:
            return [num_index[complement], i]

        # Otherwise remember this number for later
        num_index[num] = i


print(sum_two([2, 7, 11, 15], 9))   # [0, 1]  because 2 + 7 = 9
print(sum_two([3, 2, 4], 6))        # [1, 2]  because 2 + 4 = 6
print(sum_two([3, 3], 6))           # [0, 1]  was [0, 0] before the fix
```

## heaps/median_stream.py

```python
import bisect

def running_median(nums):
    sorted_nums = []
    medians = []
    for num in nums:
        bisect.insort(sorted_nums, num)   
        # insert in the right place, keeping it sorted
        mid = len(sorted_nums) // 2
        if len(sorted_nums) % 2 == 1:
            medians.append(sorted_nums[mid])
        else:
            medians.append((sorted_nums[mid - 1] + sorted_nums[mid]) / 2)
    return medians

print(running_median([5, 15, 1, 3]))   # [5, 10.0, 5, 4.0]

```

## heaps/min_meeting_rooms.py

```python
import heapq


# Find the fewest rooms needed so every meeting can happen
def min_meeting_rooms(start, end):
    # Pair each start with its end, then sort so the earliest meeting comes first
    meetings = sorted(zip(start, end))

    # One entry per room in use: the time that room becomes free.
    # It's a heap, so the room that frees up soonest is always rooms[0].
    rooms = []

    # Go through the meetings one by one
    for s, e in meetings:

        # If the soonest-free room is free before this meeting starts, give it up
        # (this meeting will take it over below)
        if rooms and rooms[0] <= s:
            heapq.heappop(rooms)

        # This meeting takes a room until it ends
        heapq.heappush(rooms, e)

    # Rooms still in the heap = the most rooms ever needed at once
    return len(rooms)


# Tests
print(min_meeting_rooms([0, 5, 15], [30, 10, 20]))                 # 2
print(min_meeting_rooms([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]))   # 3
print(min_meeting_rooms([7, 2], [10, 4]))                          # 1
```

## linked_lists/circular_linked_list.py

```python
# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Print a circular list: stop when we arrive back at the head
def print_circular(head):
    if head is None:
        return
    current = head
    while True:
        print(current.data, end=" ")
        current = current.next
        if current is head:
            break
    print()


# Return True if the list has a loop, False if it ends at None (Floyd's cycle detection)
def has_cycle(head):
    # Both start at the head: slow moves 1 step at a time, fast moves 2
    slow = head
    fast = head

    # Same condition as get_middle: stop if fast can't take 2 more steps
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        # Fast has lapped slow: they can only meet if they're going round a loop
        if fast is slow:
            return True

    # Fast reached the end of the list, so there's no loop
    return False


# Test 1: circular list 10 -> 20 -> 30 -> back to 10
first = ListNode(10)
first.next = ListNode(20)
first.next.next = ListNode(30)
first.next.next.next = first
print_circular(first)        # 10 20 30
print(has_cycle(first))      # True

# Test 2: normal list 1 -> 2 -> 3 -> None
a = ListNode(1)
a.next = ListNode(2)
a.next.next = ListNode(3)
print(has_cycle(a))          # False

# Test 3: loop that does not go back to the head: 1 -> 2 -> 3 -> 4 -> back to 2
b = ListNode(1)
b.next = ListNode(2)
b.next.next = ListNode(3)
b.next.next.next = ListNode(4)
b.next.next.next.next = b.next
print(has_cycle(b))          # True

# Test 4: single node, no loop
print(has_cycle(ListNode(7)))  # False

# Test 5: empty list
print(has_cycle(None))       # False
```

## linked_lists/find_middle.py

```python
import sys


# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Find the middle node with two pointers: slow moves 1 step, fast moves 2.
# When fast reaches the end, slow is at the middle.
def get_middle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow.data


def main():
    # Read n, then the n values that follow
    tokens = sys.stdin.read().split()
    n = int(tokens[0])
    values = list(map(int, tokens[1:n + 1]))

    # Build the list: create the head, then attach each value to the tail
    head = ListNode(values[0])
    temp = head
    for value in values[1:]:
        temp.next = ListNode(value)
        temp = temp.next

    # Print the middle value
    print(get_middle(head))


if __name__ == "__main__":
    main()
```

## linked_lists/insert_in_sorted.py

```python
# A single node in the linked list: holds a value and a link to the next node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Add a value to the end of the list and return the head
def insert_at_tail(head, val):
    n = Node(val)

    # Empty list: the new node becomes the head
    if head is None:
        return n

    # Walk to the last node, then attach the new node after it
    temp = head
    while temp.next is not None:
        temp = temp.next
    temp.next = n
    return head


# Print every value in the list on one line
def display(head):
    temp = head
    while temp is not None:
        print(temp.data, end=" ")
        temp = temp.next
    print()


# Insert a value into a sorted list so it stays sorted, and return the head
def insert_in_sorted_linked_list(head, data):
    new_node = Node(data)

    # Empty list, or the new value is smaller than the first: put it at the front
    if head is None or data < head.data:
        new_node.next = head
        return new_node

    # Walk until the next node is not smaller than the new value
    temp = head
    while temp.next is not None and temp.next.data < data:
        temp = temp.next

    # Slot the new node in between temp and temp.next
    new_node.next = temp.next
    temp.next = new_node
    return head


def main():
    # Build the starting list: 25 36 47 58 69 80
    head = None
    for val in [25, 36, 47, 58, 69, 80]:
        head = insert_at_tail(head, val)
    display(head)

    # Insert new values: each one lands in its sorted position
    head = insert_in_sorted_linked_list(head, 19)
    display(head)
    head = insert_in_sorted_linked_list(head, 100)
    display(head)
    head = insert_in_sorted_linked_list(head, 5)
    display(head)


if __name__ == "__main__":
    main()
```

## linked_lists/merge_two_sorted_lists.py

```python
# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


# Merge two sorted linked lists into one sorted list, reusing the existing nodes
def merge_two_lists(a, b):
    # A dummy node to build on, so the first real node needs no special case
    dummy = ListNode(0)
    tail = dummy

    # Attach whichever front node is smaller, then move along that list
    while a is not None and b is not None:
        if a.data <= b.data:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    # One list is used up: attach the rest of the other one
    tail.next = a if a is not None else b

    # The real list starts after the dummy
    return dummy.next


# Helpers for the tests: build a list from Python values, and turn one back into a Python list
def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head):
    out = []
    while head is not None:
        out.append(head.data)
        head = head.next
    return out


print(to_list(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))))   # [1, 1, 2, 3, 4, 4]
print(to_list(merge_two_lists(build([]), build([0]))))                # [0]
print(to_list(merge_two_lists(build([]), build([]))))                 # []
```

## linked_lists/reverse_linked_list.py

```python
import sys


# A single node in the linked list: holds a value and a link to the next node
class ListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


# Reverse the list by flipping each arrow to point backwards, and return the new head
def reverse_list(head):
    prev = None
    curr = head

    while curr is not None:
        nxt = curr.next     # remember the rest of the list
        curr.next = prev    # flip this node's arrow to point backwards
        prev = curr         # move prev forward
        curr = nxt          # move curr forward

    # curr has walked off the end; prev is the old last node, now the head
    return prev


# Print every value in the list on one line
def print_list(head):
    while head is not None:
        print(head.data, end=" ")
        head = head.next
    print()


def main():
    # Read n, then the n values that follow
    tokens = sys.stdin.read().split()
    n = int(tokens[0])
    values = list(map(int, tokens[1:n + 1]))

    # Build the list: create the head, then attach each value to the tail
    head = ListNode(values[0])
    temp = head
    for value in values[1:]:
        temp.next = ListNode(value)
        temp = temp.next

    # Reverse it and print the result
    head = reverse_list(head)
    print_list(head)


if __name__ == "__main__":
    main()
```

## low_level_design/lfu_cache.py

```python
from collections import OrderedDict, defaultdict


# LFU = Least Frequently Used.
# When the cache is full, throw out the key used the fewest times.
# If there's a tie, throw out the one used longest ago.
class LFUCache:

    # Set up an empty cache
    def __init__(self, capacity):
        self.capacity = capacity              # the most keys it can hold
        self.values = {}                      # key -> value
        self.counts = {}                      # key -> how many times it's been used
        self.buckets = defaultdict(OrderedDict)   # count -> keys with that count, oldest first
        self.min_count = 0                    # the lowest count in the cache

    # A key was used again: move it up from its bucket to the next one
    def _bump(self, key):
        # Take it out of its current bucket
        count = self.counts[key]
        del self.buckets[count][key]

        # If that was the last key in the lowest bucket, the lowest count goes up by 1
        if count == self.min_count and not self.buckets[count]:
            self.min_count += 1

        # Put it at the end (newest) of the next bucket up
        self.counts[key] = count + 1
        self.buckets[count + 1][key] = None

    # Return the value, or -1 if the key isn't here. Reading counts as a use.
    def get(self, key):
        if key not in self.values:
            return -1
        self._bump(key)
        return self.values[key]

    # Add a key, or update one that's already here
    def put(self, key, value):
        # A cache with no room can't hold anything
        if self.capacity == 0:
            return

        # Key already here: change its value and count it as a use
        if key in self.values:
            self.values[key] = value
            self._bump(key)
            return

        # Cache full: remove the oldest key in the lowest bucket
        if len(self.values) == self.capacity:
            old_key, _ = self.buckets[self.min_count].popitem(last=False)
            del self.values[old_key]
            del self.counts[old_key]

        # Add the new key: it has been used once, so it goes in bucket 1
        self.values[key] = value
        self.counts[key] = 1
        self.buckets[1][key] = None
        self.min_count = 1


# Test
cache = LFUCache(2)
cache.put(1, "a")     # counts: 1 used once
cache.put(2, "b")     # counts: 1 once, 2 once
print(cache.get(1))   # a    (1 now used twice)
cache.put(3, "c")     # full: 2 has the lowest count, so 2 goes
print(cache.get(2))   # -1
print(cache.get(3))   # c    (1 and 3 both used twice)
cache.put(4, "d")     # full: 1 and 3 tie; 1 was used longer ago, so 1 goes
print(cache.get(1))   # -1
print(cache.get(3))   # c
print(cache.get(4))   # d
```

## low_level_design/lru_cache.py

```python
import random
import threading
from collections import OrderedDict


# LRU = Least Recently Used: when the cache is full, throw out the item
# that hasn't been used for the longest time.
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()      # a dict that remembers order: oldest first, newest last
        self.lock = threading.Lock()   # only one thread may change the cache at a time

    # Return the value, or -1 if missing. Reading counts as "using" it.
    def get(self, key):
        with self.lock:
            if key not in self.data:
                return -1
            self.data.move_to_end(key)   # mark as most recently used
            return self.data[key]

    # Add or update a value. If that makes the cache too big, drop the oldest.
    def put(self, key, value):
        with self.lock:
            if key in self.data:
                self.data.move_to_end(key)
            self.data[key] = value
            if len(self.data) > self.capacity:
                self.data.popitem(last=False)   # last=False removes from the front (oldest)


# Test 1: one thread, step by step
cache = LRUCache(2)
cache.put(1, "a")
cache.put(2, "b")
print(cache.get(1))   # a    (1 is now the most recently used)
cache.put(3, "c")     # cache is full, so 2 (least recently used) is thrown out
print(cache.get(2))   # -1
print(cache.get(3))   # c
cache.put(4, "d")     # throws out 1
print(cache.get(1))   # -1
print(cache.get(4))   # d


# Test 2: many threads using the same cache at once
shared = LRUCache(50)

def worker():
    for _ in range(10_000):
        key = random.randint(1, 100)
        if random.random() < 0.5:
            shared.put(key, key * 10)
        else:
            value = shared.get(key)
            assert value == -1 or value == key * 10   # never a wrong value

threads = [threading.Thread(target=worker) for _ in range(8)]
for t in threads:
    t.start()
for t in threads:
    t.join()   # wait for every thread to finish

print("size after 8 threads:", len(shared.data))   # 50, never more than capacity
```

## low_level_design/lru_cache_linked_list.py

```python
# LRU cache built by hand: a hash map + a doubly linked list.
#   - The dict finds a key's node instantly.
#   - The linked list keeps the order: most recently used at the front, least at the back.
# Both get and put are O(1).


# A node has arrows both ways, so it can unhook itself from the middle in O(1)
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.nodes = {}   # key -> node

        # Two dummy nodes mark the ends, so we never have to check for None
        #   head <-> [most recent] <-> ... <-> [least recent] <-> tail
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head

    # Unhook a node from wherever it is
    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    # Put a node right after head (the most recently used spot)
    def _add_to_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        # It was just used: move it to the front
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key, value):
        # Already there: drop the old node; the new one goes to the front below
        if key in self.nodes:
            self._remove(self.nodes[key])

        node = Node(key, value)
        self.nodes[key] = node
        self._add_to_front(node)

        # Over capacity: the node just before tail is the least recently used
        if len(self.nodes) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.nodes[lru.key]   # this is why each node stores its key


cache = LRUCache(2)
cache.put(1, "a")
cache.put(2, "b")
print(cache.get(1))   # a    (1 moves to the front)
cache.put(3, "c")     # full: removes 2, the least recently used
print(cache.get(2))   # -1
print(cache.get(3))   # c
cache.put(4, "d")     # removes 1
print(cache.get(1))   # -1
print(cache.get(4))   # d
```

## low_level_design/parking_lot.py

```python
import math
from datetime import datetime

# Which spot sizes each vehicle type can use, smallest first,
# so a vehicle takes the smallest spot that fits
FITS = {
    "motorcycle": ["small", "medium", "large"],
    "car": ["medium", "large"],
    "van": ["large"],
}

HOURLY_RATE = 2  # euro per hour, any part of an hour counts as a full hour


# A vehicle: its registration plate and what type it is
class Vehicle:
    def __init__(self, plate, kind):
        self.plate = plate
        self.kind = kind


# One parking space: an id, a size and whichever vehicle is in it (None if empty)
class ParkingSpot:
    def __init__(self, spot_id, size):
        self.spot_id = spot_id
        self.size = size
        self.vehicle = None

    def is_free(self):
        return self.vehicle is None


# Handed out on entry: records who parked, where and when
class Ticket:
    def __init__(self, vehicle, spot, entry_time):
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = entry_time


# The car park itself: holds the spots and the tickets for vehicles currently inside
class ParkingLot:
    def __init__(self, spots):
        self.spots = spots
        self.tickets = {}  # hash map: plate -> ticket

    # Find the smallest free spot that fits, park the vehicle and return a ticket.
    # Returns None if there is no suitable space.
    def park(self, vehicle, entry_time):
        if vehicle.plate in self.tickets:
            raise ValueError(f"{vehicle.plate} is already parked")

        for size in FITS[vehicle.kind]:
            for spot in self.spots:
                if spot.size == size and spot.is_free():
                    spot.vehicle = vehicle
                    ticket = Ticket(vehicle, spot, entry_time)
                    self.tickets[vehicle.plate] = ticket
                    return ticket
        return None

    # Free the vehicle's spot and return the fee in euro
    def leave(self, plate, exit_time):
        if plate not in self.tickets:
            raise ValueError(f"{plate} is not parked here")

        ticket = self.tickets.pop(plate)
        ticket.spot.vehicle = None

        hours = math.ceil((exit_time - ticket.entry_time).total_seconds() / 3600)
        hours = max(hours, 1)  # minimum charge of 1 hour
        return hours * HOURLY_RATE

    # Count free spots by size
    def free_spots(self):
        counts = {"small": 0, "medium": 0, "large": 0}
        for spot in self.spots:
            if spot.is_free():
                counts[spot.size] += 1
        return counts


def main():
    # Build a small car park: 1 small, 2 medium, 1 large
    lot = ParkingLot([
        ParkingSpot("S1", "small"),
        ParkingSpot("M1", "medium"),
        ParkingSpot("M2", "medium"),
        ParkingSpot("L1", "large"),
    ])

    morning = datetime(2026, 11, 19, 9, 0)
    print("Free:", lot.free_spots())

    # Park a few vehicles
    for plate, kind in [("26-D-1234", "car"), ("25-C-5678", "car"),
                        ("24-G-999", "motorcycle"), ("23-KY-42", "van")]:
        ticket = lot.park(Vehicle(plate, kind), morning)
        print(f"{plate} ({kind}) -> {ticket.spot.spot_id}")

    print("Free:", lot.free_spots())

    # A third car: both medium spots and the large one are taken
    ticket = lot.park(Vehicle("22-L-111", "car"), morning)
    print("22-L-111 (car) ->", "no space" if ticket is None else ticket.spot.spot_id)

    # First car leaves after 2 hours 10 minutes, so it pays for 3 hours
    fee = lot.leave("26-D-1234", datetime(2026, 11, 19, 11, 10))
    print(f"26-D-1234 pays €{fee}")
    print("Free:", lot.free_spots())


if __name__ == "__main__":
    main()
```

## low_level_design/restaurant_waitlist.py

```python
import random
import threading
from collections import OrderedDict


# A restaurant with tables and a waitlist, safe to use from many threads at once.
# Rules:
#   - A party gets the smallest free table that fits them.
#   - If nothing fits, they join the waitlist in arrival order.
#   - When a table frees up, it goes to the earliest waiting party that fits it.
class Restaurant:
    def __init__(self, tables):
        self.tables = tables             # table id -> number of seats
        self.seated = {}                 # table id -> party name (occupied tables only)
        self.waitlist = OrderedDict()    # party name -> party size, oldest first
        self.lock = threading.Lock()     # one thread at a time changes anything
        self.seat_count = 0              # how many times a party has been seated

    # A party arrives. Returns the table they get, or None if they have to wait.
    def arrive(self, name, size):
        with self.lock:
            if name in self.waitlist or name in self.seated.values():
                raise ValueError(f"{name} is already here")
            if size > max(self.tables.values()):
                raise ValueError(f"no table can seat {size}")

            table = self._smallest_free_table(size)
            if table is not None:
                self._seat(name, table)
                return table
            self.waitlist[name] = size
            return None

    # A waiting party gives up. Returns True if they were on the list.
    def leave_waitlist(self, name):
        with self.lock:
            return self.waitlist.pop(name, None) is not None

    # A party leaves their table. Seat the earliest waiting party that fits it.
    # Returns the name of the party seated, or None.
    def free_table(self, table):
        with self.lock:
            if table not in self.seated:
                return None
            del self.seated[table]

            for name, size in self.waitlist.items():
                if size <= self.tables[table]:
                    del self.waitlist[name]
                    self._seat(name, table)
                    return name
            return None

    # --- helpers: only called while the lock is already held ---

    def _smallest_free_table(self, size):
        best = None
        for table, seats in self.tables.items():
            if table not in self.seated and seats >= size:
                if best is None or seats < self.tables[best]:
                    best = table
        return best

    def _seat(self, name, table):
        assert table not in self.seated, "table double-booked"
        self.seated[table] = name
        self.seat_count += 1


# Test 1: one thread, step by step
r = Restaurant({"T1": 2, "T2": 4, "T3": 6})
print(r.arrive("Murphy", 2))      # T1  (smallest table that fits)
print(r.arrive("Byrne", 4))       # T2
print(r.arrive("Kelly", 5))       # T3
print(r.arrive("Walsh", 3))       # None (waiting: no free table)
print(r.arrive("Ryan", 2))        # None (waiting)
print(r.free_table("T1"))         # Ryan  (Walsh, 3 people, doesn't fit a 2-seat table)
print(r.free_table("T2"))         # Walsh
print(r.leave_waitlist("Nobody")) # False


# Test 2: 8 threads hitting the same restaurant at once
shared = Restaurant({f"T{i}": random.choice([2, 4, 6]) for i in range(10)})
arrived = 0
left = 0
counter_lock = threading.Lock()

def host(thread_id):
    global arrived, left
    for i in range(2_000):
        action = random.random()
        if action < 0.5:
            shared.arrive(f"{thread_id}-{i}", random.randint(1, 6))
            with counter_lock:
                arrived += 1
        elif action < 0.6:
            if shared.leave_waitlist(f"{thread_id}-{random.randint(0, i)}"):
                with counter_lock:
                    left += 1
        else:
            shared.free_table(f"T{random.randint(0, 9)}")

threads = [threading.Thread(target=host, args=(t,)) for t in range(8)]
for t in threads:
    t.start()
for t in threads:
    t.join()

# Every party is accounted for exactly once: seated, still waiting, or gave up
print("arrived:", arrived)
print("seated + waiting + left:", shared.seat_count + len(shared.waitlist) + left)
print("same party at two tables:", len(set(shared.seated.values())) != len(shared.seated))
```

## low_level_design/ticket_reservation.py

```python
import heapq
import itertools
import random
import threading
import time

HOLD_SECONDS = 10 * 60   # a hold lasts 10 minutes
MAX_PER_USER = 4         # held + bought, per user


# Users can hold tickets for 10 minutes, then confirm (buy) or release them.
# Holds that run out are given back automatically. Safe to use from many threads.
class TicketReservation:
    def __init__(self, total_tickets, clock=time.monotonic):
        self.available = total_tickets
        self.sold = 0
        self.clock = clock               # passed in so tests can fake the time
        self.holds = {}                  # hold id -> (user, quantity, expiry time)
        self.expiry_queue = []           # heap of (expiry time, hold id): soonest on top
        self.per_user = {}               # user -> tickets held + bought
        self.next_id = itertools.count(1)
        self.lock = threading.Lock()

    # Hold some tickets. Returns a hold id, or raises ValueError saying why not.
    def hold(self, user, quantity):
        with self.lock:
            self._expire_old_holds()

            if quantity < 1:
                raise ValueError("quantity must be at least 1")
            if self.per_user.get(user, 0) + quantity > MAX_PER_USER:
                raise ValueError(f"{user} would go over {MAX_PER_USER} tickets")
            if quantity > self.available:
                raise ValueError("not enough tickets left")

            hold_id = next(self.next_id)
            expires = self.clock() + HOLD_SECONDS
            self.holds[hold_id] = (user, quantity, expires)
            heapq.heappush(self.expiry_queue, (expires, hold_id))
            self.available -= quantity
            self.per_user[user] = self.per_user.get(user, 0) + quantity
            return hold_id

    # Buy the held tickets. Returns False if the hold has expired or doesn't exist.
    def confirm(self, hold_id):
        with self.lock:
            self._expire_old_holds()
            if hold_id not in self.holds:
                return False
            user, quantity, _ = self.holds.pop(hold_id)
            self.sold += quantity
            # per_user stays the same: bought tickets still count towards the cap
            return True

    # Give held tickets back early. Returns False if there was nothing to release.
    def release(self, hold_id):
        with self.lock:
            self._expire_old_holds()
            if hold_id not in self.holds:
                return False
            self._give_back(hold_id)
            return True

    def tickets_left(self):
        with self.lock:
            self._expire_old_holds()
            return self.available

    # Public so a background thread could call it on a timer if wanted
    def expire_old_holds(self):
        with self.lock:
            self._expire_old_holds()

    # --- helpers: only called while the lock is already held ---

    # Pop every hold whose time is up, soonest first, and give its tickets back
    def _expire_old_holds(self):
        now = self.clock()
        while self.expiry_queue and self.expiry_queue[0][0] <= now:
            _, hold_id = heapq.heappop(self.expiry_queue)
            if hold_id in self.holds:   # skip holds already confirmed or released
                self._give_back(hold_id)

    def _give_back(self, hold_id):
        user, quantity, _ = self.holds.pop(hold_id)
        self.available += quantity
        self.per_user[user] -= quantity


def try_hold(system, user, quantity):
    try:
        return system.hold(user, quantity)
    except ValueError as e:
        return f"refused: {e}"


# Test 1: one thread, with a fake clock we can move forward by hand
fake_now = [0]
t = TicketReservation(10, clock=lambda: fake_now[0])

a = try_hold(t, "aoife", 3)
print("aoife holds 3:", a)                     # 1
print("aoife holds 2 more:", try_hold(t, "aoife", 2))   # refused: over 4
b = try_hold(t, "sean", 4)
print("sean holds 4:", b)                      # 2
print("left:", t.tickets_left())               # 3

print("sean confirms:", t.confirm(b))          # True
fake_now[0] += 11 * 60                         # 11 minutes pass
print("left after aoife's hold expires:", t.tickets_left())   # 6
print("aoife confirms too late:", t.confirm(a))               # False
print("aoife holds 4 now:", try_hold(t, "aoife", 4))          # 3 (her old hold no longer counts)
print("sean holds 1 more:", try_hold(t, "sean", 1))           # refused: already bought 4


# Test 2: 8 threads, 200 tickets, 50 users fighting over them
shared = TicketReservation(200)

def buyer():
    for _ in range(2_000):
        user = f"user{random.randint(1, 50)}"
        try:
            hold_id = shared.hold(user, random.randint(1, 4))
        except ValueError:
            continue
        if random.random() < 0.3:
            shared.confirm(hold_id)
        else:
            shared.release(hold_id)

threads = [threading.Thread(target=buyer) for _ in range(8)]
for th in threads:
    th.start()
for th in threads:
    th.join()

held = sum(q for _, q, _ in shared.holds.values())
print("available + held + sold:", shared.available + held + shared.sold)   # 200
print("anyone over the cap:", any(n > MAX_PER_USER for n in shared.per_user.values()))   # False
print("sold:", shared.sold)
```

## queues/sliding_window_rate_limiter.py

```python
from collections import deque


# Given request times (in order), decide which are allowed:
# at most `limit` requests in any `window` seconds
def rate_limit(request_times, limit, window):
    recent = deque()   # times of allowed requests still inside the window
    results = []

    for now in request_times:
        # Drop requests that are now outside the window
        while recent and recent[0] <= now - window:
            recent.popleft()

        # Room left: allow it and remember it. Otherwise block it.
        if len(recent) < limit:
            recent.append(now)
            results.append(True)
        else:
            results.append(False)

    return results


# 3 requests per 10 seconds
print(rate_limit([1, 2, 3, 4, 11, 12, 13], limit=3, window=10))
# [True, True, True, False, True, True, True]
# t=4 is blocked: 1, 2 and 3 are all within the last 10 seconds
# t=11, 12, 13 are allowed: 1, 2 and 3 drop out one by one
```

## queues/token_bucket.py

```python
import time


# Token bucket rate limiter: allows short bursts, but limits the average rate.
#   - The bucket holds up to `capacity` tokens and refills at `rate` tokens per second.
#   - Each request uses 1 token; no token means the request is refused (HTTP 429).
# A class, because the bucket has to persist between requests.
class TokenBucket:

    # Start full, so a client can burst up to `capacity` requests straight away
    def __init__(self, capacity, rate, clock=time.monotonic):
        self.capacity = capacity
        self.rate = rate
        self.clock = clock            # passed in so tests can fake time
        self.tokens = capacity
        self.last = clock()

    # Allow this request? Refill for the time passed first, then try to spend a token.
    def allow(self):
        now = self.clock()

        # Add the tokens earned since last time, without going over capacity
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now

        # A token is available: spend it and allow the request
        if self.tokens >= 1:
            self.tokens -= 1
            return True

        # Bucket empty: refuse
        return False


# Test: bucket of 3, refilling at 1 token per second
fake_now = [0.0]
bucket = TokenBucket(capacity=3, rate=1, clock=lambda: fake_now[0])

print([bucket.allow() for _ in range(4)])   # [True, True, True, False]  burst of 3, then empty
fake_now[0] += 1                            # 1 second later: 1 token back
print(bucket.allow(), bucket.allow())       # True False
fake_now[0] += 10                           # long pause: refills, but only up to 3
print([bucket.allow() for _ in range(4)])   # [True, True, True, False]
```

## sorting/bitonic_sort.py

```python
# Bitonic sort. Only works when the list length is a power of 2 (1, 2, 4, 8, 16...).
# "Bitonic" = goes up then down, like 1 4 8 7 3.


# Put a[i] and a[j] in the right order for the chosen direction
def compare_and_swap(a, i, j, ascending):
    if (a[i] > a[j]) == ascending:
        a[i], a[j] = a[j], a[i]


# Turn an up-then-down section into a sorted one:
# compare each item with the one half a section away, then do the same to each half
def bitonic_merge(a, low, count, ascending):
    if count > 1:
        half = count // 2
        for i in range(low, low + half):
            compare_and_swap(a, i, i + half, ascending)
        bitonic_merge(a, low, half, ascending)
        bitonic_merge(a, low + half, half, ascending)


# Sort the first half up and the second half down (making it up-then-down),
# then merge the whole section in the direction we want
def bitonic_sort(a, low, count, ascending):
    if count > 1:
        half = count // 2
        bitonic_sort(a, low, half, True)
        bitonic_sort(a, low + half, half, False)
        bitonic_merge(a, low, count, ascending)


# Sort the whole list in place
def sort(a, ascending=True):
    n = len(a)
    if n & (n - 1) != 0:
        raise ValueError("length must be a power of 2")
    bitonic_sort(a, 0, n, ascending)


a = [3, 7, 4, 8, 6, 2, 1, 5]
sort(a)
print(a)   # [1, 2, 3, 4, 5, 6, 7, 8]

b = [3, 7, 4, 8, 6, 2, 1, 5]
sort(b, ascending=False)
print(b)   # [8, 7, 6, 5, 4, 3, 2, 1]
```

## sorting/merge_sort.py

```python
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
```

## sorting/quick_sort.py

```python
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
```

## stacks/min_stack.py

```python
# A stack that can also return its smallest value instantly (O(1)).
# Needs a class: the stack has to stay around between calls.
class MinStack:

    # Each entry stores (value, smallest value in the stack at that point)
    def __init__(self):
        self.stack = []

    # Push the value along with the smallest so far (this value, or the old smallest)
    def push(self, val):
        smallest = val if not self.stack else min(val, self.stack[-1][1])
        self.stack.append((val, smallest))

    # Remove the top. The entry below already knows the smallest without it.
    def pop(self):
        self.stack.pop()

    # The value on top
    def top(self):
        return self.stack[-1][0]

    # The smallest value, read straight off the top entry
    def get_min(self):
        return self.stack[-1][1]


s = MinStack()
s.push(5)
s.push(2)
s.push(7)
print(s.get_min())   # 2
s.pop()              # removes 7
print(s.get_min())   # 2
s.pop()              # removes 2
print(s.get_min())   # 5
print(s.top())       # 5
```

## stacks/next_greater_element.py

```python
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
```

## stacks/valid_parentheses.py

```python
# Are the brackets in s correctly opened and closed? e.g. "([]{})" yes, "(]" no
def is_valid(s):
    # Each closing bracket and the opening bracket it must match
    pairs = {")": "(", "]": "[", "}": "{"}

    # Opening brackets still waiting to be closed; the most recent one is on top
    stack = []

    for ch in s:
        # Closing bracket: it must match the most recent unclosed opening bracket
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()

        # Opening bracket: wait for its partner
        else:
            stack.append(ch)

    # Valid only if every opening bracket was closed
    return not stack


print(is_valid("()[]{}"))   # True
print(is_valid("([]{})"))   # True
print(is_valid("(]"))       # False  wrong type
print(is_valid("([)]"))     # False  closed in the wrong order
print(is_valid("(("))       # False  never closed
print(is_valid(")"))        # False  nothing to close
```

## system_design/circuit_breaker.py

```python
import time
from collections import deque


# Circuit breaker with three states:
#   closed    -> requests pass; trip to open if the error rate in the window is too high
#   open      -> fail fast with the fallback; after the cooldown, try half_open
#   half_open -> let a few test requests through; all succeed -> closed, any fails -> open
# (For many threads, wrap call()'s state changes in a lock, as in the LRU cache.)
class CircuitBreaker:

    # Settings: trip at 50% errors over at least 20 requests in the last 10 seconds
    def __init__(self, failure_rate=0.5, min_requests=20, window=10,
                 cooldown=30, trial_requests=3, clock=time.monotonic):
        self.failure_rate = failure_rate
        self.min_requests = min_requests
        self.window = window
        self.cooldown = cooldown
        self.trial_requests = trial_requests
        self.clock = clock               # passed in so tests can fake time

        self.state = "closed"
        self.results = deque()           # (time, succeeded?) for recent requests
        self.opened_at = 0
        self.trials_left = 0
        self.trial_successes = 0

    # Run fn through the breaker. On failure or while open, return fallback() instead.
    def call(self, fn, fallback):
        now = self.clock()

        # Open: fail fast until the cooldown is over, then start testing
        if self.state == "open":
            if now - self.opened_at < self.cooldown:
                return fallback()
            self.state = "half_open"
            self.trials_left = self.trial_requests
            self.trial_successes = 0

        # Half-open: only a few test requests get through
        if self.state == "half_open":
            if self.trials_left == 0:
                return fallback()
            self.trials_left -= 1

        # Try the real call
        try:
            result = fn()
        except Exception:
            self._record(now, False)
            return fallback()
        self._record(now, True)
        return result

    # Update the state after a success or failure
    def _record(self, now, ok):
        # Half-open: one failure reopens; enough successes close the breaker
        if self.state == "half_open":
            if not ok:
                self._open(now)
            else:
                self.trial_successes += 1
                if self.trial_successes == self.trial_requests:
                    self.state = "closed"
                    self.results.clear()
            return

        # Closed: keep only results inside the time window
        self.results.append((now, ok))
        while self.results and self.results[0][0] <= now - self.window:
            self.results.popleft()

        # Too many errors (with enough requests to be meaningful): trip open
        failures = sum(1 for _, good in self.results if not good)
        if len(self.results) >= self.min_requests and failures / len(self.results) >= self.failure_rate:
            self._open(now)

    def _open(self, now):
        self.state = "open"
        self.opened_at = now
        self.results.clear()


# Test with a fake clock and an origin we can switch between healthy and failing
fake_now = [0.0]
origin_up = [True]

def fetch_from_origin():
    if not origin_up[0]:
        raise ConnectionError("origin down")
    return "fresh segment"

def serve_stale():
    return "stale segment"

cb = CircuitBreaker(clock=lambda: fake_now[0])

print(cb.call(fetch_from_origin, serve_stale), cb.state)   # fresh segment closed

origin_up[0] = False
for _ in range(20):
    fake_now[0] += 0.1
    cb.call(fetch_from_origin, serve_stale)
print("after 20 failures:", cb.state)                       # open

origin_up[0] = True
print(cb.call(fetch_from_origin, serve_stale), cb.state)   # stale segment open (still cooling down)

fake_now[0] += 31                                           # cooldown over
for _ in range(3):
    cb.call(fetch_from_origin, serve_stale)
print("after 3 good test requests:", cb.state)              # closed
```

## system_design/consistent_hashing.py

```python
import bisect
import hashlib


# Turn any text into a big number. (Python's own hash() changes every run, so use md5.)
def h(text):
    return int(hashlib.md5(text.encode()).hexdigest(), 16)


# --- Plain hashing: server = hash % number of servers ---

def pick_modulo(key, servers):
    return servers[h(key) % len(servers)]


# --- Consistent hashing ---

# Place each server on the ring several times ("virtual nodes") so the load evens out.
# Returns two lists: the sorted positions, and which server sits at each position.
def build_ring(servers, copies=100):
    spots = sorted((h(f"{s}#{i}"), s) for s in servers for i in range(copies))
    positions = [p for p, _ in spots]
    owners = [s for _, s in spots]
    return positions, owners


# Find the key's position, then go clockwise to the first server after it
def pick_ring(key, ring):
    positions, owners = ring
    i = bisect.bisect(positions, h(key))   # binary search: O(log n)
    if i == len(positions):                # past the last server: wrap round to the first
        i = 0
    return owners[i]


# --- Compare: add a 5th server and count how many keys have to move ---

keys = [f"user{i}" for i in range(100_000)]
before = ["A", "B", "C", "D"]
after = ["A", "B", "C", "D", "E"]

moved = sum(pick_modulo(k, before) != pick_modulo(k, after) for k in keys)
print(f"plain hashing:      {moved / len(keys):.0%} of keys moved")

ring_before, ring_after = build_ring(before), build_ring(after)
moved = sum(pick_ring(k, ring_before) != pick_ring(k, ring_after) for k in keys)
print(f"consistent hashing: {moved / len(keys):.0%} of keys moved")

# How evenly are keys spread across the 5 servers?
for copies in (1, 100):
    ring = build_ring(after, copies)
    counts = {s: 0 for s in after}
    for k in keys:
        counts[pick_ring(k, ring)] += 1
    print(f"{copies:>3} spot(s) per server:", {s: f"{c / len(keys):.0%}" for s, c in counts.items()})
```

## system_design/hash_ring.py

```python
import bisect
import hashlib


# Consistent hash ring with virtual nodes, plus add_node / remove_node.
# A class, because the ring has to persist as servers come and go.
class Ring:

    # Start with some servers; each gets `vnodes` points on the ring
    def __init__(self, nodes=(), vnodes=150):
        self.vnodes = vnodes
        self.keys = []     # sorted ring positions (binary search over these)
        self.owner = {}    # ring position -> server
        for n in nodes:
            self.add_node(n)

    # A stable hash (Python's hash() changes between runs)
    def _h(self, s):
        return int(hashlib.md5(s.encode()).hexdigest(), 16)

    # Put the server's virtual nodes on the ring, keeping the positions sorted
    def add_node(self, node):
        for i in range(self.vnodes):
            pos = self._h(f"{node}#{i}")
            bisect.insort(self.keys, pos)
            self.owner[pos] = node

    # Take the server's virtual nodes off the ring; its keys fall to the next server clockwise
    def remove_node(self, node):
        for i in range(self.vnodes):
            pos = self._h(f"{node}#{i}")
            self.keys.pop(bisect.bisect_left(self.keys, pos))
            del self.owner[pos]

    # The server that owns key: the first ring position clockwise, wrapping round. O(log V).
    def get(self, key):
        if not self.keys:
            return None
        i = bisect.bisect(self.keys, self._h(key)) % len(self.keys)
        return self.owner[self.keys[i]]

    # The first k DIFFERENT servers clockwise: replicas, or spreading a hot key over k servers
    def get_nodes(self, key, k):
        result = []
        i = bisect.bisect(self.keys, self._h(key))
        for step in range(len(self.keys)):
            node = self.owner[self.keys[(i + step) % len(self.keys)]]
            if node not in result:
                result.append(node)
                if len(result) == k:
                    break
        return result


# Tests
ring = Ring(["A", "B", "C", "D"])
keys = [f"/live/segment{i}.ts" for i in range(100_000)]
before = {k: ring.get(k) for k in keys}

# Adding a 5th server should move about 1/5 of keys, all of them TO the new server
ring.add_node("E")
moved = [k for k in keys if ring.get(k) != before[k]]
print(f"after add_node: {len(moved) / len(keys):.0%} moved, all to E: {all(ring.get(k) == 'E' for k in moved)}")

# Removing it again should put every key back where it was
ring.remove_node("E")
print("after remove_node, back to the original:", all(ring.get(k) == before[k] for k in keys))

# 3 different servers for one key (e.g. replicate a hot segment)
print("hot key on:", ring.get_nodes("/live/segment42.ts", 3))
```

## system_design/power_of_two_choices.py

```python
import random


# Send n requests to n servers and report the busiest server's load.
#   choices=1: plain random
#   choices=2: power of two choices (pick 2 at random, send to the less loaded one)
def max_load(n, choices):
    load = [0] * n

    for _ in range(n):
        # Pick `choices` servers at random and use the least loaded of them
        candidates = random.sample(range(n), choices)
        best = min(candidates, key=lambda s: load[s])
        load[best] += 1

    return max(load)


# Average over a few runs: plain random vs two choices
random.seed(1)
for n in (1_000, 100_000):
    one = sum(max_load(n, 1) for _ in range(5)) / 5
    two = sum(max_load(n, 2) for _ in range(5)) / 5
    print(f"{n:>7} servers: busiest server gets {one:.1f} requests (random) vs {two:.1f} (two choices)")
```

## system_design/retry_with_backoff.py

```python
import random
import time


# Caps retries at a share of normal traffic (e.g. 10%), so retries can't
# multiply the load during an outage. Needs a class: the budget persists between calls.
class RetryBudget:

    # Start with a few tokens; each normal request earns `ratio` of a token
    def __init__(self, ratio=0.1, max_tokens=10):
        self.ratio = ratio
        self.max_tokens = max_tokens
        self.tokens = max_tokens

    def on_request(self):
        self.tokens = min(self.max_tokens, self.tokens + self.ratio)

    # A retry costs one whole token; no tokens left means no retry
    def can_retry(self):
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False


# Call fn, retrying failures with exponential backoff and FULL jitter:
#   wait a random time between 0 and min(cap, base * 2^attempt)
# The randomness stops thousands of clients retrying at the same moment.
def call_with_retries(fn, budget, max_attempts=4, base=0.1, cap=2.0, sleep=time.sleep):
    budget.on_request()

    for attempt in range(max_attempts):
        try:
            return fn()
        except Exception:
            # Out of attempts, or the budget says stop: give up
            if attempt == max_attempts - 1 or not budget.can_retry():
                raise
            # Wait a random time, with the upper limit doubling each attempt
            sleep(random.uniform(0, min(cap, base * 2 ** attempt)))


# Test: a call that fails twice then works, with sleeping recorded instead of done
waits = []
attempts = [0]

def flaky():
    attempts[0] += 1
    if attempts[0] < 3:
        raise ConnectionError("try again")
    return "ok"

budget = RetryBudget()
print(call_with_retries(flaky, budget, sleep=waits.append))   # ok
print("waited:", [round(w, 3) for w in waits])               # 2 random waits, under 0.1 then 0.2

# During an outage the budget runs out, so retries stop instead of piling up
def always_down():
    raise ConnectionError("down")

budget = RetryBudget(max_tokens=3)
for _ in range(20):
    try:
        call_with_retries(always_down, budget, sleep=lambda s: None)
    except ConnectionError:
        pass
print("tokens left after 20 failing calls:", round(budget.tokens, 1))   # close to 0
```

## system_design/url_shortener.py

```python
# URL shortener, the part you might be asked to code:
# give each link a unique number, and turn that number into a short code.

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"   # 62 characters


# Number -> short code (like writing the number in base 62 instead of base 10)
def encode(n):
    if n == 0:
        return ALPHABET[0]
    code = ""
    while n > 0:
        n, digit = divmod(n, 62)
        code = ALPHABET[digit] + code   # add each digit to the front
    return code


# Short code -> number (the reverse)
def decode(code):
    n = 0
    for ch in code:
        n = n * 62 + ALPHABET.index(ch)
    return n


# The "database": short code -> long URL
links = {}

# The next unused number. (In a real system, each server gets its own block of
# numbers from a central counter, so two servers never use the same one.)
next_number = 10_000_000_000


# Save a long URL and return its short link
def shorten(long_url):
    global next_number
    code = encode(next_number)
    next_number += 1
    links[code] = long_url
    return "https://sho.rt/" + code


# Find the long URL for a code (None means "not found")
def resolve(code):
    return links.get(code)


# Tests
print(encode(125), decode("21"))         # 21 125
print(len(encode(62 ** 7 - 1)))          # 7  (7 characters = 3.5 trillion links)
short = shorten("https://example.com/a/very/long/path")
print(short)                             # https://sho.rt/aUKYOA
print(resolve(short[-6:]))               # https://example.com/a/very/long/path
```

## trees/level_order.py

```python
from collections import deque

from tree_node import build_tree


# Visit the tree row by row (breadth-first search). Returns a list per row.
def level_order(root):
    # Empty tree: no rows
    if root is None:
        return []

    rows = []
    queue = deque([root])   # nodes waiting to be visited, in order

    while queue:
        # Everything in the queue right now is exactly one row
        row = []
        for _ in range(len(queue)):
            node = queue.popleft()
            row.append(node.val)

            # Children join the back of the queue: they belong to the next row
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        rows.append(row)

    return rows


#        3
#       / \
#      9   20
#         /  \
#        15   7
print(level_order(build_tree([3, 9, 20, None, None, 15, 7])))   # [[3], [9, 20], [15, 7]]
print(level_order(build_tree([1])))                             # [[1]]
print(level_order(build_tree([])))                              # []
```

## trees/lowest_common_ancestor.py

```python
from tree_node import build_tree, find


# Lowest common ancestor: the deepest node that has both p and q below it
# (a node counts as being below itself).
def lowest_common_ancestor(root, p, q):
    # Fell off the tree, or found one of the two: report it upwards
    if root is None or root is p or root is q:
        return root

    # Look for p and q on each side
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    # One on each side: this node is where their paths split, so it's the answer
    if left and right:
        return root

    # Both on one side (or only one found so far): pass that side's result up
    return left or right


# Simpler version for a binary SEARCH tree: values tell you which way to go
def lowest_common_ancestor_bst(root, p, q):
    node = root
    while node:
        # Both smaller: the answer is on the left
        if p.val < node.val and q.val < node.val:
            node = node.left
        # Both bigger: the answer is on the right
        elif p.val > node.val and q.val > node.val:
            node = node.right
        # They split here (or one of them is this node): found it
        else:
            return node


#            3
#          /   \
#         5     1
#        / \   / \
#       6   2 0   8
#          / \
#         7   4
root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])
print(lowest_common_ancestor(root, find(root, 5), find(root, 1)).val)   # 3
print(lowest_common_ancestor(root, find(root, 5), find(root, 4)).val)   # 5 (5 is above 4)
print(lowest_common_ancestor(root, find(root, 7), find(root, 6)).val)   # 5

#        6
#       / \
#      2   8
#     / \ / \
#    0  4 7  9
bst = build_tree([6, 2, 8, 0, 4, 7, 9])
print(lowest_common_ancestor_bst(bst, find(bst, 2), find(bst, 8)).val)   # 6
print(lowest_common_ancestor_bst(bst, find(bst, 0), find(bst, 4)).val)   # 2
```

## trees/max_depth.py

```python
from tree_node import build_tree


# How many levels deep the tree goes (the longest path from the root down to a leaf)
def max_depth(root):
    # Empty tree has depth 0
    if root is None:
        return 0

    # This node is 1 level, plus whichever side goes deeper
    return 1 + max(max_depth(root.left), max_depth(root.right))


print(max_depth(build_tree([3, 9, 20, None, None, 15, 7])))   # 3
print(max_depth(build_tree([1, None, 2])))                    # 2
print(max_depth(build_tree([])))                              # 0
```

## trees/traversals.py

```python
from tree_node import build_tree


# Three ways to visit every node. They only differ in WHEN the node itself is recorded:
#   preorder:  node, left, right   (node first)
#   inorder:   left, node, right   (node in the middle)
#   postorder: left, right, node   (node last)


def preorder(root):
    # Empty tree: nothing to visit
    if root is None:
        return []
    # This node, then everything on the left, then everything on the right
    return [root.val] + preorder(root.left) + preorder(root.right)


def inorder(root):
    if root is None:
        return []
    # Everything on the left, then this node, then everything on the right
    return inorder(root.left) + [root.val] + inorder(root.right)


def postorder(root):
    if root is None:
        return []
    # Everything on the left, then everything on the right, then this node
    return postorder(root.left) + postorder(root.right) + [root.val]


# Inorder without recursion, using a stack (interviewers sometimes ask for this)
def inorder_iterative(root):
    result = []
    stack = []
    node = root

    while node is not None or stack:
        # Go as far left as possible, remembering the path on the stack
        while node is not None:
            stack.append(node)
            node = node.left

        # Visit the deepest unvisited node, then try its right side
        node = stack.pop()
        result.append(node.val)
        node = node.right

    return result


#        1
#       / \
#      2   3
#     / \
#    4   5
root = build_tree([1, 2, 3, 4, 5])
print(preorder(root))            # [1, 2, 4, 5, 3]
print(inorder(root))             # [4, 2, 5, 1, 3]
print(postorder(root))           # [4, 5, 2, 3, 1]
print(inorder_iterative(root))   # [4, 2, 5, 1, 3]
```

## trees/tree_node.py

```python
from collections import deque


# Shared helpers for the tree problems in this folder.


# A node in a binary tree: a value and up to two children
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


# Build a tree from a list in level order (row by row), with None for a missing child.
#   [3, 9, 20, None, None, 15, 7]  ->       3
#                                          / \
#                                         9   20
#                                            /  \
#                                           15   7
def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])   # nodes still waiting for their children
    i = 1

    # Give each waiting node its left child, then its right child, from the list
    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


# Find the node holding a value (used by the tests)
def find(root, val):
    if root is None or root.val == val:
        return root
    return find(root.left, val) or find(root.right, val)
```

## trees/validate_bst.py

```python
from tree_node import build_tree


# Is this a binary search tree?
# Rule: EVERYTHING in a node's left side is smaller, EVERYTHING in its right side is bigger.
def is_valid_bst(root):

    # Each node must sit strictly between a lower and an upper limit
    def check(node, low, high):
        # Empty side: nothing can break the rule
        if node is None:
            return True

        # This node is outside the limits it inherited from above
        if not (low < node.val < high):
            return False

        # Going left: everything must be smaller than this node (new upper limit).
        # Going right: everything must be bigger than this node (new lower limit).
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    # The root can be anything
    return check(root, float("-inf"), float("inf"))


#        5
#       / \
#      3   8
#     / \ / \
#    2  4 7  9
print(is_valid_bst(build_tree([5, 3, 8, 2, 4, 7, 9])))   # True

#        5
#       / \
#      4   6
#         / \
#        3   7     <- 3 is in 5's RIGHT side but smaller than 5
print(is_valid_bst(build_tree([5, 4, 6, None, None, 3, 7])))   # False

print(is_valid_bst(build_tree([2, 2])))   # False (equal values aren't allowed)
```

## two_pointers/container_with_most_water.py

```python
# Each number is the height of a wall. Pick two walls that hold the most water.
# Water held = distance between the walls x the shorter wall's height.
def max_area(heights):
    # Start with the widest pair: one pointer at each end
    left, right = 0, len(heights) - 1
    best = 0

    while left < right:
        # Water between these two walls
        width = right - left
        best = max(best, width * min(heights[left], heights[right]))

        # Move the SHORTER wall inwards. Moving the taller one can't help:
        # the width shrinks and the shorter wall still limits the height.
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1

    return best


print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))   # 49  walls 8 and 7, distance 7
print(max_area([1, 1]))                        # 1
```

## two_pointers/longest_substring_no_repeats.py

```python
# Length of the longest stretch of s with no repeated characters (sliding window)
def longest_unique(s):
    # Where each character was last seen
    last_seen = {}

    # The window is s[start .. i]; it never contains a repeat
    start = 0
    best = 0

    for i, ch in enumerate(s):
        # ch is already inside the window: move the start just past its last position
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1

        # Record this character and measure the window
        last_seen[ch] = i
        best = max(best, i - start + 1)

    return best


print(longest_unique("abcabcbb"))   # 3  "abc"
print(longest_unique("bbbbb"))      # 1  "b"
print(longest_unique("pwwkew"))     # 3  "wke"
print(longest_unique(""))           # 0
```

## two_pointers/three_sum.py

```python
# All the different groups of 3 numbers that add up to 0 (no repeated groups)
def three_sum(nums):
    # Sorting lets two pointers move towards the right total, and puts repeats side by side
    nums = sorted(nums)
    result = []

    # Fix the first number, then find two more that cancel it out
    for i in range(len(nums) - 2):
        # Skip a first number we've already tried
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left, right = i + 1, len(nums) - 1

        while left < right:
            total = nums[i] + nums[left] + nums[right]

            # Too small: move left up to a bigger number
            if total < 0:
                left += 1
            # Too big: move right down to a smaller number
            elif total > 0:
                right -= 1
            # Found one: record it, then skip repeats on both sides
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
                while left < right and nums[right] == nums[right + 1]:
                    right -= 1

    return result


print(three_sum([-1, 0, 1, 2, -1, -4]))   # [[-1, -1, 2], [-1, 0, 1]]
print(three_sum([0, 0, 0, 0]))            # [[0, 0, 0]]
print(three_sum([1, 2, 3]))               # []
```

