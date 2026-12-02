import random


# Send n requests to n servers and report the busiest server's load.
#   choices=1: plain random
#   choices=2: power of two choices (pick 2 at random, send to the less loaded one)
def max_load(n, choices):
    load = [0] * n

    for _ in range(n):
        # Pick `choices` servers at random and use the least loaded of them
        candidates = random.sample(range(n), choices)
        best = min(candidates, key=lambda s: load[s])
        load[best] += 1

    return max(load)


# Average over a few runs: plain random vs two choices
random.seed(1)
for n in (1_000, 100_000):
    one = sum(max_load(n, 1) for _ in range(5)) / 5
    two = sum(max_load(n, 2) for _ in range(5)) / 5
    print(f"{n:>7} servers: busiest server gets {one:.1f} requests (random) vs {two:.1f} (two choices)")
