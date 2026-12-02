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
