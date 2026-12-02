import bisect
import hashlib


# Consistent hash ring with virtual nodes, plus add_node / remove_node.
# A class, because the ring has to persist as servers come and go.
class Ring:

    # Start with some servers; each gets `vnodes` points on the ring
    def __init__(self, nodes=(), vnodes=150):
        self.vnodes = vnodes
        self.keys = []     # sorted ring positions (binary search over these)
        self.owner = {}    # ring position -> server
        for n in nodes:
            self.add_node(n)

    # A stable hash (Python's hash() changes between runs)
    def _h(self, s):
        return int(hashlib.md5(s.encode()).hexdigest(), 16)

    # Put the server's virtual nodes on the ring, keeping the positions sorted
    def add_node(self, node):
        for i in range(self.vnodes):
            pos = self._h(f"{node}#{i}")
            bisect.insort(self.keys, pos)
            self.owner[pos] = node

    # Take the server's virtual nodes off the ring; its keys fall to the next server clockwise
    def remove_node(self, node):
        for i in range(self.vnodes):
            pos = self._h(f"{node}#{i}")
            self.keys.pop(bisect.bisect_left(self.keys, pos))
            del self.owner[pos]

    # The server that owns key: the first ring position clockwise, wrapping round. O(log V).
    def get(self, key):
        if not self.keys:
            return None
        i = bisect.bisect(self.keys, self._h(key)) % len(self.keys)
        return self.owner[self.keys[i]]

    # The first k DIFFERENT servers clockwise: replicas, or spreading a hot key over k servers
    def get_nodes(self, key, k):
        result = []
        i = bisect.bisect(self.keys, self._h(key))
        for step in range(len(self.keys)):
            node = self.owner[self.keys[(i + step) % len(self.keys)]]
            if node not in result:
                result.append(node)
                if len(result) == k:
                    break
        return result


# Tests
ring = Ring(["A", "B", "C", "D"])
keys = [f"/live/segment{i}.ts" for i in range(100_000)]
before = {k: ring.get(k) for k in keys}

# Adding a 5th server should move about 1/5 of keys, all of them TO the new server
ring.add_node("E")
moved = [k for k in keys if ring.get(k) != before[k]]
print(f"after add_node: {len(moved) / len(keys):.0%} moved, all to E: {all(ring.get(k) == 'E' for k in moved)}")

# Removing it again should put every key back where it was
ring.remove_node("E")
print("after remove_node, back to the original:", all(ring.get(k) == before[k] for k in keys))

# 3 different servers for one key (e.g. replicate a hot segment)
print("hot key on:", ring.get_nodes("/live/segment42.ts", 3))
