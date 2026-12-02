import time
from collections import deque


# Circuit breaker with three states:
#   closed    -> requests pass; trip to open if the error rate in the window is too high
#   open      -> fail fast with the fallback; after the cooldown, try half_open
#   half_open -> let a few test requests through; all succeed -> closed, any fails -> open
# (For many threads, wrap call()'s state changes in a lock, as in the LRU cache.)
class CircuitBreaker:

    # Settings: trip at 50% errors over at least 20 requests in the last 10 seconds
    def __init__(self, failure_rate=0.5, min_requests=20, window=10,
                 cooldown=30, trial_requests=3, clock=time.monotonic):
        self.failure_rate = failure_rate
        self.min_requests = min_requests
        self.window = window
        self.cooldown = cooldown
        self.trial_requests = trial_requests
        self.clock = clock               # passed in so tests can fake time

        self.state = "closed"
        self.results = deque()           # (time, succeeded?) for recent requests
        self.opened_at = 0
        self.trials_left = 0
        self.trial_successes = 0

    # Run fn through the breaker. On failure or while open, return fallback() instead.
    def call(self, fn, fallback):
        now = self.clock()

        # Open: fail fast until the cooldown is over, then start testing
        if self.state == "open":
            if now - self.opened_at < self.cooldown:
                return fallback()
            self.state = "half_open"
            self.trials_left = self.trial_requests
            self.trial_successes = 0

        # Half-open: only a few test requests get through
        if self.state == "half_open":
            if self.trials_left == 0:
                return fallback()
            self.trials_left -= 1

        # Try the real call
        try:
            result = fn()
        except Exception:
            self._record(now, False)
            return fallback()
        self._record(now, True)
        return result

    # Update the state after a success or failure
    def _record(self, now, ok):
        # Half-open: one failure reopens; enough successes close the breaker
        if self.state == "half_open":
            if not ok:
                self._open(now)
            else:
                self.trial_successes += 1
                if self.trial_successes == self.trial_requests:
                    self.state = "closed"
                    self.results.clear()
            return

        # Closed: keep only results inside the time window
        self.results.append((now, ok))
        while self.results and self.results[0][0] <= now - self.window:
            self.results.popleft()

        # Too many errors (with enough requests to be meaningful): trip open
        failures = sum(1 for _, good in self.results if not good)
        if len(self.results) >= self.min_requests and failures / len(self.results) >= self.failure_rate:
            self._open(now)

    def _open(self, now):
        self.state = "open"
        self.opened_at = now
        self.results.clear()


# Test with a fake clock and an origin we can switch between healthy and failing
fake_now = [0.0]
origin_up = [True]

def fetch_from_origin():
    if not origin_up[0]:
        raise ConnectionError("origin down")
    return "fresh segment"

def serve_stale():
    return "stale segment"

cb = CircuitBreaker(clock=lambda: fake_now[0])

print(cb.call(fetch_from_origin, serve_stale), cb.state)   # fresh segment closed

origin_up[0] = False
for _ in range(20):
    fake_now[0] += 0.1
    cb.call(fetch_from_origin, serve_stale)
print("after 20 failures:", cb.state)                       # open

origin_up[0] = True
print(cb.call(fetch_from_origin, serve_stale), cb.state)   # stale segment open (still cooling down)

fake_now[0] += 31                                           # cooldown over
for _ in range(3):
    cb.call(fetch_from_origin, serve_stale)
print("after 3 good test requests:", cb.state)              # closed
