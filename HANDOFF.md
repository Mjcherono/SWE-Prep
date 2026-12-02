# Interview prep handoff (from a Claude Code session, 1 December 2026)

I'm preparing for software engineer interviews, including an Amazon CloudFront loop. I practise in Python. I worked through the topics below with Claude Code and want to continue here.

## How I like to work
- Explain simply, as if to a beginner, using everyday comparisons.
- Write the full solution for me (tested where possible), with a short comment on every block. Don't give me fill-in-the-blank exercises unless I ask.
- Use plain functions; only use a class when state has to persist between calls (caches, rate limiters and so on).
- Keep explanations short: the key idea, a small trace or table, complexity, and the point interviewers look for.
- When I say "make it simple", cut it down to the essentials.
- My Amazon Leadership Principle (STAR) stories are already prepared, so we don't need to cover those.

## Covered so far (my files are in a local folder called SDE-Preparation/, organised by topic)
- **arrays:** rotate array (juggling, slicing, reversal), max rotation sum, sorted triplet, mountain subarray queries, wave array, max path sum of two sorted arrays, min distance between x and y, largest and second largest, third largest, convert 0s to 5s, prefix sums (range sum, subarray sum equals k)
- **hashing:** two sum, first non-repeating character, top k frequent, find duplicates, remove duplicates
- **linked lists:** find middle (slow/fast), insert into sorted list, reverse, circular lists and cycle detection (Floyd), merge two sorted lists
- **trees:** traversals (recursive and iterative), max depth, level order (BFS), validate BST, lowest common ancestor
- **graphs:** number of islands (DFS), shortest path in a grid (BFS), course schedule (3-colour DFS), Dijkstra / network delay, union-find, minimum time to finish tasks with dependencies (topological sort)
- **stacks:** valid parentheses, next greater element (monotonic stack), min stack
- **two pointers / sliding window:** container with most water, 3Sum, longest substring without repeats
- **binary search:** classic, lower bound, first and last position, rotated array, binary search on the answer (eating speed)
- **heaps:** running median (two heaps), minimum meeting rooms
- **greedy:** max meetings in one room, max meetings in k rooms, merge intervals
- **dynamic programming:** climbing stairs, house robber, coin change, longest increasing subsequence (O(n²) and O(n log n)), longest common subsequence
- **sorting:** merge sort, quick sort (random pivot), bitonic sort
- **backtracking / tries:** word search in a grid for many words (trie plus DFS)
- **low-level design:** parking lot, restaurant waitlist (thread-safe), ticket reservation with 10-minute holds and a 4-ticket cap, LRU cache (OrderedDict, and hash map plus doubly linked list, plus a thread-safe version), LFU cache
- **system design concepts:** CDN (including how DNS and anycast pick an edge), load balancers and algorithms (including power of two choices), consistent hashing with virtual nodes (with add/remove node), sharding, replication, caching patterns, message queues, Kafka (partitions, offsets, consumer groups), rate limiters (token bucket, sliding window), circuit breaker, retries with backoff, jitter and a retry budget, distributed cache design, URL shortener
- **Python basics:** classes, `__init__` and `self`, locks and race conditions, why -1 is used as "not found", dict `.get()`

## Points from my CloudFront notes to remember
- Redis Cluster uses 16,384 fixed hash slots (CRC16 mod 16384), not consistent hashing.
- Kafka's default partitioner is murmur2(key) mod number of partitions, so adding partitions remaps keys.
- I still need to check the current details of how CloudFront routes viewers to edge locations (DNS latency-based routing vs anycast) before stating them.

## Possible next steps
- Timed mock interviews: give me a problem, I talk through it, you review.
- More system design: news feed, chat app, notification system; SQL vs NoSQL, indexes, the CAP theorem.
- More low-level design: elevator system, vending machine; SOLID principles and common design patterns.
- CloudFront-specific deep dives: live event traffic spikes, origin shield, cache keys and TTLs.
