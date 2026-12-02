import random
import threading
from collections import OrderedDict


# LRU = Least Recently Used: when the cache is full, throw out the item
# that hasn't been used for the longest time.
class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = OrderedDict()      # a dict that remembers order: oldest first, newest last
        self.lock = threading.Lock()   # only one thread may change the cache at a time

    # Return the value, or -1 if missing. Reading counts as "using" it.
    def get(self, key):
        with self.lock:
            if key not in self.data:
                return -1
            self.data.move_to_end(key)   # mark as most recently used
            return self.data[key]

    # Add or update a value. If that makes the cache too big, drop the oldest.
    def put(self, key, value):
        with self.lock:
            if key in self.data:
                self.data.move_to_end(key)
            self.data[key] = value
            if len(self.data) > self.capacity:
                self.data.popitem(last=False)   # last=False removes from the front (oldest)


# Test 1: one thread, step by step
cache = LRUCache(2)
cache.put(1, "a")
cache.put(2, "b")
print(cache.get(1))   # a    (1 is now the most recently used)
cache.put(3, "c")     # cache is full, so 2 (least recently used) is thrown out
print(cache.get(2))   # -1
print(cache.get(3))   # c
cache.put(4, "d")     # throws out 1
print(cache.get(1))   # -1
print(cache.get(4))   # d


# Test 2: many threads using the same cache at once
shared = LRUCache(50)

def worker():
    for _ in range(10_000):
        key = random.randint(1, 100)
        if random.random() < 0.5:
            shared.put(key, key * 10)
        else:
            value = shared.get(key)
            assert value == -1 or value == key * 10   # never a wrong value

threads = [threading.Thread(target=worker) for _ in range(8)]
for t in threads:
    t.start()
for t in threads:
    t.join()   # wait for every thread to finish

print("size after 8 threads:", len(shared.data))   # 50, never more than capacity
