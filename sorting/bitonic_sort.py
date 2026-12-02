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
