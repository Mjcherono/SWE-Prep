import random
import time


# Caps retries at a share of normal traffic (e.g. 10%), so retries can't
# multiply the load during an outage. Needs a class: the budget persists between calls.
class RetryBudget:

    # Start with a few tokens; each normal request earns `ratio` of a token
    def __init__(self, ratio=0.1, max_tokens=10):
        self.ratio = ratio
        self.max_tokens = max_tokens
        self.tokens = max_tokens

    def on_request(self):
        self.tokens = min(self.max_tokens, self.tokens + self.ratio)

    # A retry costs one whole token; no tokens left means no retry
    def can_retry(self):
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False


# Call fn, retrying failures with exponential backoff and FULL jitter:
#   wait a random time between 0 and min(cap, base * 2^attempt)
# The randomness stops thousands of clients retrying at the same moment.
def call_with_retries(fn, budget, max_attempts=4, base=0.1, cap=2.0, sleep=time.sleep):
    budget.on_request()

    for attempt in range(max_attempts):
        try:
            return fn()
        except Exception:
            # Out of attempts, or the budget says stop: give up
            if attempt == max_attempts - 1 or not budget.can_retry():
                raise
            # Wait a random time, with the upper limit doubling each attempt
            sleep(random.uniform(0, min(cap, base * 2 ** attempt)))


# Test: a call that fails twice then works, with sleeping recorded instead of done
waits = []
attempts = [0]

def flaky():
    attempts[0] += 1
    if attempts[0] < 3:
        raise ConnectionError("try again")
    return "ok"

budget = RetryBudget()
print(call_with_retries(flaky, budget, sleep=waits.append))   # ok
print("waited:", [round(w, 3) for w in waits])               # 2 random waits, under 0.1 then 0.2

# During an outage the budget runs out, so retries stop instead of piling up
def always_down():
    raise ConnectionError("down")

budget = RetryBudget(max_tokens=3)
for _ in range(20):
    try:
        call_with_retries(always_down, budget, sleep=lambda s: None)
    except ConnectionError:
        pass
print("tokens left after 20 failing calls:", round(budget.tokens, 1))   # close to 0
