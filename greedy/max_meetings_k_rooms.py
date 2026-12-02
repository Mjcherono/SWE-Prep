import bisect


# k rooms. Fit in as many meetings as possible (no overlaps within a room).
# Returns how many meetings fit.
def max_meetings_k_rooms(start, end, k):
    # Same rule as one room: look at meetings in order of END time
    meetings = sorted(zip(start, end), key=lambda m: m[1])

    # When each room becomes free, kept in sorted order. All rooms start free.
    free_at = [float("-inf")] * k

    count = 0

    # Go through the meetings one by one
    for s, e in meetings:

        # Find the room that became free most recently, but still in time for this meeting.
        # bisect_right finds where s would go; the room just before that spot is the one we want.
        i = bisect.bisect_right(free_at, s) - 1

        # No room is free in time: skip this meeting
        if i < 0:
            continue

        # Book that room until this meeting ends (keep the list sorted)
        free_at.pop(i)
        bisect.insort(free_at, e)
        count += 1

    return count


# Tests
print(max_meetings_k_rooms([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9], 1))   # 4  (same as one room)
print(max_meetings_k_rooms([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9], 2))   # 5  (all 6 would need 3 rooms)
print(max_meetings_k_rooms([1, 2, 3], [10, 4, 5], 2))                    # 2
