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
