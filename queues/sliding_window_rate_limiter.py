from collections import deque


# Given request times (in order), decide which are allowed:
# at most `limit` requests in any `window` seconds
def rate_limit(request_times, limit, window):
    recent = deque()   # times of allowed requests still inside the window
    results = []

    for now in request_times:
        # Drop requests that are now outside the window
        while recent and recent[0] <= now - window:
            recent.popleft()

        # Room left: allow it and remember it. Otherwise block it.
        if len(recent) < limit:
            recent.append(now)
            results.append(True)
        else:
            results.append(False)

    return results


# 3 requests per 10 seconds
print(rate_limit([1, 2, 3, 4, 11, 12, 13], limit=3, window=10))
# [True, True, True, False, True, True, True]
# t=4 is blocked: 1, 2 and 3 are all within the last 10 seconds
# t=11, 12, 13 are allowed: 1, 2 and 3 drop out one by one
