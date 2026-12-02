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
