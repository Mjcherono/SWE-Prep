import random
import threading
from collections import OrderedDict


# A restaurant with tables and a waitlist, safe to use from many threads at once.
# Rules:
#   - A party gets the smallest free table that fits them.
#   - If nothing fits, they join the waitlist in arrival order.
#   - When a table frees up, it goes to the earliest waiting party that fits it.
class Restaurant:
    def __init__(self, tables):
        self.tables = tables             # table id -> number of seats
        self.seated = {}                 # table id -> party name (occupied tables only)
        self.waitlist = OrderedDict()    # party name -> party size, oldest first
        self.lock = threading.Lock()     # one thread at a time changes anything
        self.seat_count = 0              # how many times a party has been seated

    # A party arrives. Returns the table they get, or None if they have to wait.
    def arrive(self, name, size):
        with self.lock:
            if name in self.waitlist or name in self.seated.values():
                raise ValueError(f"{name} is already here")
            if size > max(self.tables.values()):
                raise ValueError(f"no table can seat {size}")

            table = self._smallest_free_table(size)
            if table is not None:
                self._seat(name, table)
                return table
            self.waitlist[name] = size
            return None

    # A waiting party gives up. Returns True if they were on the list.
    def leave_waitlist(self, name):
        with self.lock:
            return self.waitlist.pop(name, None) is not None

    # A party leaves their table. Seat the earliest waiting party that fits it.
    # Returns the name of the party seated, or None.
    def free_table(self, table):
        with self.lock:
            if table not in self.seated:
                return None
            del self.seated[table]

            for name, size in self.waitlist.items():
                if size <= self.tables[table]:
                    del self.waitlist[name]
                    self._seat(name, table)
                    return name
            return None

    # --- helpers: only called while the lock is already held ---

    def _smallest_free_table(self, size):
        best = None
        for table, seats in self.tables.items():
            if table not in self.seated and seats >= size:
                if best is None or seats < self.tables[best]:
                    best = table
        return best

    def _seat(self, name, table):
        assert table not in self.seated, "table double-booked"
        self.seated[table] = name
        self.seat_count += 1


# Test 1: one thread, step by step
r = Restaurant({"T1": 2, "T2": 4, "T3": 6})
print(r.arrive("Murphy", 2))      # T1  (smallest table that fits)
print(r.arrive("Byrne", 4))       # T2
print(r.arrive("Kelly", 5))       # T3
print(r.arrive("Walsh", 3))       # None (waiting: no free table)
print(r.arrive("Ryan", 2))        # None (waiting)
print(r.free_table("T1"))         # Ryan  (Walsh, 3 people, doesn't fit a 2-seat table)
print(r.free_table("T2"))         # Walsh
print(r.leave_waitlist("Nobody")) # False


# Test 2: 8 threads hitting the same restaurant at once
shared = Restaurant({f"T{i}": random.choice([2, 4, 6]) for i in range(10)})
arrived = 0
left = 0
counter_lock = threading.Lock()

def host(thread_id):
    global arrived, left
    for i in range(2_000):
        action = random.random()
        if action < 0.5:
            shared.arrive(f"{thread_id}-{i}", random.randint(1, 6))
            with counter_lock:
                arrived += 1
        elif action < 0.6:
            if shared.leave_waitlist(f"{thread_id}-{random.randint(0, i)}"):
                with counter_lock:
                    left += 1
        else:
            shared.free_table(f"T{random.randint(0, 9)}")

threads = [threading.Thread(target=host, args=(t,)) for t in range(8)]
for t in threads:
    t.start()
for t in threads:
    t.join()

# Every party is accounted for exactly once: seated, still waiting, or gave up
print("arrived:", arrived)
print("seated + waiting + left:", shared.seat_count + len(shared.waitlist) + left)
print("same party at two tables:", len(set(shared.seated.values())) != len(shared.seated))
