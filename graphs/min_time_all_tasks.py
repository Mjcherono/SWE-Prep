# Minimum time to finish every task, when tasks can run at the same time
# as long as their dependencies are done.
#   time[i]       = how long task i takes
#   dependencies  = list of (a, b) pairs: task a must finish before task b starts
def min_time(time, dependencies):
    # For each task, list the tasks it has to wait for
    needs = {task: [] for task in range(len(time))}
    for a, b in dependencies:
        needs[b].append(a)

    finish = {}   # remember answers so each task is only worked out once

    # A task finishes when its slowest dependency finishes, plus its own time
    def finish_time(task):
        if task not in finish:
            start = max((finish_time(d) for d in needs[task]), default=0)
            finish[task] = start + time[task]
        return finish[task]

    # Everything is done when the last task finishes
    return max(finish_time(task) for task in range(len(time)))


# Test 1: 0 and 1 run together; 2 needs both; 3 needs 2
#   0 (3) ─┐
#          ├─> 2 (2) ─> 3 (4)
#   1 (5) ─┘
# Longest chain: 1 -> 2 -> 3 = 5 + 2 + 4 = 11
print(min_time([3, 5, 2, 4], [(0, 2), (1, 2), (2, 3)]))   # 11

# Test 2: no dependencies, everything runs at once, so the longest task decides
print(min_time([4, 9, 2], []))                            # 9

# Test 3: a straight chain, so the times add up
print(min_time([1, 2, 3], [(0, 1), (1, 2)]))              # 6
