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
