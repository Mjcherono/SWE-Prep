import heapq


# Shortest travel time from `start` to every node, when roads take different times.
# edges: (from, to, time). Returns {node: time}; nodes that can't be reached are left out.
#
# Dijkstra = BFS for roads of different lengths. Always continue from the closest
# unfinished node (a heap gives you that instantly). Times must not be negative.
def dijkstra(n, edges, start):
    # For each node, the roads leaving it: (neighbour, time)
    roads = [[] for _ in range(n)]
    for u, v, t in edges:
        roads[u].append((v, t))

    best = {}                 # final shortest time to each finished node
    heap = [(0, start)]       # (time so far, node), closest on top

    while heap:
        time, node = heapq.heappop(heap)

        # Already finished with a shorter time: this entry is out of date, skip it
        if node in best:
            continue

        # The first time a node comes off the heap, its time is the shortest possible
        best[node] = time

        # Offer each neighbour a route through this node
        for nxt, t in roads[node]:
            if nxt not in best:
                heapq.heappush(heap, (time + t, nxt))

    return best


# "Network delay time": how long until a signal from node 0 reaches every node?
def network_delay(n, edges, start):
    best = dijkstra(n, edges, start)
    # Some node can't be reached at all
    if len(best) < n:
        return -1
    # Everyone has it once the slowest node gets it
    return max(best.values())


edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
print(dijkstra(4, edges, 0))        # {0: 0, 2: 1, 1: 3, 3: 4}  0->2->1->3 beats 0->1->3
print(network_delay(4, edges, 0))   # 4
print(network_delay(3, [(0, 1, 1)], 0))   # -1  node 2 is unreachable
