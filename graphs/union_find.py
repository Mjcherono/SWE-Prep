# Union-find (also called disjoint set): keeps track of which items are in the same group,
# and merges groups almost instantly.


# How many separate groups are there, given n items and links (a, b) between them?
def count_groups(n, links):
    # Each item starts as its own group, pointing to itself as the group's leader
    parent = list(range(n))

    # Follow the pointers up to the group's leader
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]   # path halving: skip a level, so later finds are faster
            x = parent[x]
        return x

    groups = n

    # Each link joins two groups, unless they're already the same group
    for a, b in links:
        leader_a, leader_b = find(a), find(b)
        if leader_a != leader_b:
            parent[leader_a] = leader_b   # one leader now points to the other
            groups -= 1

    return groups


# The first link that joins two items ALREADY in the same group (it closes a loop)
def redundant_link(n, links):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in links:
        leader_a, leader_b = find(a), find(b)
        # Same leader: a and b were already connected, so this link is extra
        if leader_a == leader_b:
            return (a, b)
        parent[leader_a] = leader_b

    return None


print(count_groups(5, [(0, 1), (1, 2), (3, 4)]))          # 2  {0,1,2} and {3,4}
print(count_groups(4, []))                                 # 4  nobody linked
print(redundant_link(4, [(0, 1), (1, 2), (2, 3), (3, 1)])) # (3, 1)  1-2-3 was already joined
