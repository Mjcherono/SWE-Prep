import heapq


# Find the fewest rooms needed so every meeting can happen
def min_meeting_rooms(start, end):
    # Pair each start with its end, then sort so the earliest meeting comes first
    meetings = sorted(zip(start, end))

    # One entry per room in use: the time that room becomes free.
    # It's a heap, so the room that frees up soonest is always rooms[0].
    rooms = []

    # Go through the meetings one by one
    for s, e in meetings:

        # If the soonest-free room is free before this meeting starts, give it up
        # (this meeting will take it over below)
        if rooms and rooms[0] <= s:
            heapq.heappop(rooms)

        # This meeting takes a room until it ends
        heapq.heappush(rooms, e)

    # Rooms still in the heap = the most rooms ever needed at once
    return len(rooms)


# Tests
print(min_meeting_rooms([0, 5, 15], [30, 10, 20]))                 # 2
print(min_meeting_rooms([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]))   # 3
print(min_meeting_rooms([7, 2], [10, 4]))                          # 1
