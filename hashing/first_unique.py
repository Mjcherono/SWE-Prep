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
