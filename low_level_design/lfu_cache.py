from collections import OrderedDict, defaultdict


# LFU = Least Frequently Used.
# When the cache is full, throw out the key used the fewest times.
# If there's a tie, throw out the one used longest ago.
class LFUCache:

    # Set up an empty cache
    def __init__(self, capacity):
        self.capacity = capacity              # the most keys it can hold
        self.values = {}                      # key -> value
        self.counts = {}                      # key -> how many times it's been used
        self.buckets = defaultdict(OrderedDict)   # count -> keys with that count, oldest first
        self.min_count = 0                    # the lowest count in the cache

    # A key was used again: move it up from its bucket to the next one
    def _bump(self, key):
        # Take it out of its current bucket
        count = self.counts[key]
        del self.buckets[count][key]

        # If that was the last key in the lowest bucket, the lowest count goes up by 1
        if count == self.min_count and not self.buckets[count]:
            self.min_count += 1

        # Put it at the end (newest) of the next bucket up
        self.counts[key] = count + 1
        self.buckets[count + 1][key] = None

    # Return the value, or -1 if the key isn't here. Reading counts as a use.
    def get(self, key):
        if key not in self.values:
            return -1
        self._bump(key)
        return self.values[key]

    # Add a key, or update one that's already here
    def put(self, key, value):
        # A cache with no room can't hold anything
        if self.capacity == 0:
            return

        # Key already here: change its value and count it as a use
        if key in self.values:
            self.values[key] = value
            self._bump(key)
            return

        # Cache full: remove the oldest key in the lowest bucket
        if len(self.values) == self.capacity:
            old_key, _ = self.buckets[self.min_count].popitem(last=False)
            del self.values[old_key]
            del self.counts[old_key]

        # Add the new key: it has been used once, so it goes in bucket 1
        self.values[key] = value
        self.counts[key] = 1
        self.buckets[1][key] = None
        self.min_count = 1


# Test
cache = LFUCache(2)
cache.put(1, "a")     # counts: 1 used once
cache.put(2, "b")     # counts: 1 once, 2 once
print(cache.get(1))   # a    (1 now used twice)
cache.put(3, "c")     # full: 2 has the lowest count, so 2 goes
print(cache.get(2))   # -1
print(cache.get(3))   # c    (1 and 3 both used twice)
cache.put(4, "d")     # full: 1 and 3 tie; 1 was used longer ago, so 1 goes
print(cache.get(1))   # -1
print(cache.get(3))   # c
print(cache.get(4))   # d
