import heapq


# Top K most requested URLs from edge log lines, like "2026-12-01T20:00:01 GET /live/seg42.ts 200".
# Counter (hash map) + a min-heap that never holds more than k items: O(n log k).
def top_k_urls(log_lines, k):
    # Count requests per URL (the 3rd field of each line)
    count = {}
    for line in log_lines:
        url = line.split()[2]
        count[url] = count.get(url, 0) + 1

    # Keep the k busiest URLs seen so far in a min-heap: the least busy of them is on top
    heap = []
    for url, c in count.items():
        heapq.heappush(heap, (c, url))
        # More than k: throw out the least busy, so only the top k remain
        if len(heap) > k:
            heapq.heappop(heap)

    # Busiest first
    return [url for c, url in sorted(heap, reverse=True)]


logs = [
    "2026-12-01T20:00:01 GET /live/seg42.ts 200",
    "2026-12-01T20:00:01 GET /live/seg42.ts 200",
    "2026-12-01T20:00:02 GET /live/index.m3u8 200",
    "2026-12-01T20:00:02 GET /live/seg42.ts 200",
    "2026-12-01T20:00:03 GET /live/index.m3u8 200",
    "2026-12-01T20:00:03 GET /img/logo.png 200",
]
print(top_k_urls(logs, 2))   # ['/live/seg42.ts', '/live/index.m3u8']
