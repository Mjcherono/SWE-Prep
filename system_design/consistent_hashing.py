import bisect
import hashlib


# Turn any text into a big number. (Python's own hash() changes every run, so use md5.)
def h(text):
    return int(hashlib.md5(text.encode()).hexdigest(), 16)


# --- Plain hashing: server = hash % number of servers ---

def pick_modulo(key, servers):
    return servers[h(key) % len(servers)]


# --- Consistent hashing ---

# Place each server on the ring several times ("virtual nodes") so the load evens out.
# Returns two lists: the sorted positions, and which server sits at each position.
def build_ring(servers, copies=100):
    spots = sorted((h(f"{s}#{i}"), s) for s in servers for i in range(copies))
    positions = [p for p, _ in spots]
    owners = [s for _, s in spots]
    return positions, owners


# Find the key's position, then go clockwise to the first server after it
def pick_ring(key, ring):
    positions, owners = ring
    i = bisect.bisect(positions, h(key))   # binary search: O(log n)
    if i == len(positions):                # past the last server: wrap round to the first
        i = 0
    return owners[i]


# --- Compare: add a 5th server and count how many keys have to move ---

keys = [f"user{i}" for i in range(100_000)]
before = ["A", "B", "C", "D"]
after = ["A", "B", "C", "D", "E"]

moved = sum(pick_modulo(k, before) != pick_modulo(k, after) for k in keys)
print(f"plain hashing:      {moved / len(keys):.0%} of keys moved")

ring_before, ring_after = build_ring(before), build_ring(after)
moved = sum(pick_ring(k, ring_before) != pick_ring(k, ring_after) for k in keys)
print(f"consistent hashing: {moved / len(keys):.0%} of keys moved")

# How evenly are keys spread across the 5 servers?
for copies in (1, 100):
    ring = build_ring(after, copies)
    counts = {s: 0 for s in after}
    for k in keys:
        counts[pick_ring(k, ring)] += 1
    print(f"{copies:>3} spot(s) per server:", {s: f"{c / len(keys):.0%}" for s, c in counts.items()})
