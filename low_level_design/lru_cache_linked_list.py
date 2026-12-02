# LRU cache built by hand: a hash map + a doubly linked list.
#   - The dict finds a key's node instantly.
#   - The linked list keeps the order: most recently used at the front, least at the back.
# Both get and put are O(1).


# A node has arrows both ways, so it can unhook itself from the middle in O(1)
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.nodes = {}   # key -> node

        # Two dummy nodes mark the ends, so we never have to check for None
        #   head <-> [most recent] <-> ... <-> [least recent] <-> tail
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head

    # Unhook a node from wherever it is
    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    # Put a node right after head (the most recently used spot)
    def _add_to_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        # It was just used: move it to the front
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key, value):
        # Already there: drop the old node; the new one goes to the front below
        if key in self.nodes:
            self._remove(self.nodes[key])

        node = Node(key, value)
        self.nodes[key] = node
        self._add_to_front(node)

        # Over capacity: the node just before tail is the least recently used
        if len(self.nodes) > self.capacity:
            lru = self.tail.prev
            self._remove(lru)
            del self.nodes[lru.key]   # this is why each node stores its key


cache = LRUCache(2)
cache.put(1, "a")
cache.put(2, "b")
print(cache.get(1))   # a    (1 moves to the front)
cache.put(3, "c")     # full: removes 2, the least recently used
print(cache.get(2))   # -1
print(cache.get(3))   # c
cache.put(4, "d")     # removes 1
print(cache.get(1))   # -1
print(cache.get(4))   # d
