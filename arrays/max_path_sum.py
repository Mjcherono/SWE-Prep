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
