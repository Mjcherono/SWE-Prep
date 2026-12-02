import heapq
import itertools
import random
import threading
import time

HOLD_SECONDS = 10 * 60   # a hold lasts 10 minutes
MAX_PER_USER = 4         # held + bought, per user


# Users can hold tickets for 10 minutes, then confirm (buy) or release them.
# Holds that run out are given back automatically. Safe to use from many threads.
class TicketReservation:
    def __init__(self, total_tickets, clock=time.monotonic):
        self.available = total_tickets
        self.sold = 0
        self.clock = clock               # passed in so tests can fake the time
        self.holds = {}                  # hold id -> (user, quantity, expiry time)
        self.expiry_queue = []           # heap of (expiry time, hold id): soonest on top
        self.per_user = {}               # user -> tickets held + bought
        self.next_id = itertools.count(1)
        self.lock = threading.Lock()

    # Hold some tickets. Returns a hold id, or raises ValueError saying why not.
    def hold(self, user, quantity):
        with self.lock:
            self._expire_old_holds()

            if quantity < 1:
                raise ValueError("quantity must be at least 1")
            if self.per_user.get(user, 0) + quantity > MAX_PER_USER:
                raise ValueError(f"{user} would go over {MAX_PER_USER} tickets")
            if quantity > self.available:
                raise ValueError("not enough tickets left")

            hold_id = next(self.next_id)
            expires = self.clock() + HOLD_SECONDS
            self.holds[hold_id] = (user, quantity, expires)
            heapq.heappush(self.expiry_queue, (expires, hold_id))
            self.available -= quantity
            self.per_user[user] = self.per_user.get(user, 0) + quantity
            return hold_id

    # Buy the held tickets. Returns False if the hold has expired or doesn't exist.
    def confirm(self, hold_id):
        with self.lock:
            self._expire_old_holds()
            if hold_id not in self.holds:
                return False
            user, quantity, _ = self.holds.pop(hold_id)
            self.sold += quantity
            # per_user stays the same: bought tickets still count towards the cap
            return True

    # Give held tickets back early. Returns False if there was nothing to release.
    def release(self, hold_id):
        with self.lock:
            self._expire_old_holds()
            if hold_id not in self.holds:
                return False
            self._give_back(hold_id)
            return True

    def tickets_left(self):
        with self.lock:
            self._expire_old_holds()
            return self.available

    # Public so a background thread could call it on a timer if wanted
    def expire_old_holds(self):
        with self.lock:
            self._expire_old_holds()

    # --- helpers: only called while the lock is already held ---

    # Pop every hold whose time is up, soonest first, and give its tickets back
    def _expire_old_holds(self):
        now = self.clock()
        while self.expiry_queue and self.expiry_queue[0][0] <= now:
            _, hold_id = heapq.heappop(self.expiry_queue)
            if hold_id in self.holds:   # skip holds already confirmed or released
                self._give_back(hold_id)

    def _give_back(self, hold_id):
        user, quantity, _ = self.holds.pop(hold_id)
        self.available += quantity
        self.per_user[user] -= quantity


def try_hold(system, user, quantity):
    try:
        return system.hold(user, quantity)
    except ValueError as e:
        return f"refused: {e}"


# Test 1: one thread, with a fake clock we can move forward by hand
fake_now = [0]
t = TicketReservation(10, clock=lambda: fake_now[0])

a = try_hold(t, "aoife", 3)
print("aoife holds 3:", a)                     # 1
print("aoife holds 2 more:", try_hold(t, "aoife", 2))   # refused: over 4
b = try_hold(t, "sean", 4)
print("sean holds 4:", b)                      # 2
print("left:", t.tickets_left())               # 3

print("sean confirms:", t.confirm(b))          # True
fake_now[0] += 11 * 60                         # 11 minutes pass
print("left after aoife's hold expires:", t.tickets_left())   # 6
print("aoife confirms too late:", t.confirm(a))               # False
print("aoife holds 4 now:", try_hold(t, "aoife", 4))          # 3 (her old hold no longer counts)
print("sean holds 1 more:", try_hold(t, "sean", 1))           # refused: already bought 4


# Test 2: 8 threads, 200 tickets, 50 users fighting over them
shared = TicketReservation(200)

def buyer():
    for _ in range(2_000):
        user = f"user{random.randint(1, 50)}"
        try:
            hold_id = shared.hold(user, random.randint(1, 4))
        except ValueError:
            continue
        if random.random() < 0.3:
            shared.confirm(hold_id)
        else:
            shared.release(hold_id)

threads = [threading.Thread(target=buyer) for _ in range(8)]
for th in threads:
    th.start()
for th in threads:
    th.join()

held = sum(q for _, q, _ in shared.holds.values())
print("available + held + sold:", shared.available + held + shared.sold)   # 200
print("anyone over the cap:", any(n > MAX_PER_USER for n in shared.per_user.values()))   # False
print("sold:", shared.sold)
