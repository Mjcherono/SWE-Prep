# n courses, and prerequisites like (a, b): you must take b before a.
# Can you finish every course? Only if the prerequisites don't form a loop.
#
# DFS with three colours finds loops:
#   WHITE = not visited yet, GREY = on the current path, BLACK = fully checked, no loop
# Reaching a GREY course again means we've gone round in a circle.
WHITE, GREY, BLACK = 0, 1, 2


def can_finish(n, prerequisites):
    # For each course, the courses it needs first
    needs = [[] for _ in range(n)]
    for a, b in prerequisites:
        needs[a].append(b)

    colour = [WHITE] * n

    # True if following prerequisites from this course leads to a loop
    def has_loop(course):
        # Back on the current path: a loop
        if colour[course] == GREY:
            return True
        # Already checked earlier: no loop from here
        if colour[course] == BLACK:
            return False

        # Explore everything this course needs, with it marked as "on the path"
        colour[course] = GREY
        for before in needs[course]:
            if has_loop(before):
                return True

        # Finished with no loop found
        colour[course] = BLACK
        return False

    # Check from every course (the graph might be in separate pieces)
    return not any(has_loop(c) for c in range(n))


print(can_finish(2, [(1, 0)]))                   # True   take 0, then 1
print(can_finish(2, [(1, 0), (0, 1)]))           # False  each needs the other
print(can_finish(4, [(1, 0), (2, 1), (3, 2)]))   # True   a chain
print(can_finish(3, [(0, 1), (1, 2), (2, 0)]))   # False  a 3-course loop
