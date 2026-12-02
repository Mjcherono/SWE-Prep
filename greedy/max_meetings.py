# One meeting room. Pick as many meetings as possible with no overlaps.
# Returns the meeting numbers chosen (numbered from 1), in the order they happen.
def max_meetings(start, end):
    # Pair each meeting's times with its number: (start, end, number)
    meetings = [(start[i], end[i], i + 1) for i in range(len(start))]

    # Greedy rule: always take the meeting that FINISHES first
    meetings.sort(key=lambda m: m[1])

    chosen = []
    room_free_at = -1   # the room is free from the start

    # Take each meeting that starts once the room is free
    for s, e, number in meetings:
        if s >= room_free_at:
            chosen.append(number)
            room_free_at = e

    return chosen


print(max_meetings([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]))   # [1, 2, 4, 5]
