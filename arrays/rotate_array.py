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
