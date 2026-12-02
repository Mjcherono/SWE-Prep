import time


# Token bucket rate limiter: allows short bursts, but limits the average rate.
#   - The bucket holds up to `capacity` tokens and refills at `rate` tokens per second.
#   - Each request uses 1 token; no token means the request is refused (HTTP 429).
# A class, because the bucket has to persist between requests.
class TokenBucket:

    # Start full, so a client can burst up to `capacity` requests straight away
    def __init__(self, capacity, rate, clock=time.monotonic):
        self.capacity = capacity
        self.rate = rate
        self.clock = clock            # passed in so tests can fake time
        self.tokens = capacity
        self.last = clock()

    # Allow this request? Refill for the time passed first, then try to spend a token.
    def allow(self):
        now = self.clock()

        # Add the tokens earned since last time, without going over capacity
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now

        # A token is available: spend it and allow the request
        if self.tokens >= 1:
            self.tokens -= 1
            return True

        # Bucket empty: refuse
        return False


# Test: bucket of 3, refilling at 1 token per second
fake_now = [0.0]
bucket = TokenBucket(capacity=3, rate=1, clock=lambda: fake_now[0])

print([bucket.allow() for _ in range(4)])   # [True, True, True, False]  burst of 3, then empty
fake_now[0] += 1                            # 1 second later: 1 token back
print(bucket.allow(), bucket.allow())       # True False
fake_now[0] += 10                           # long pause: refills, but only up to 3
print([bucket.allow() for _ in range(4)])   # [True, True, True, False]
