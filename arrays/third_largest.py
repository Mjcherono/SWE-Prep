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
