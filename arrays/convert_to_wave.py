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
