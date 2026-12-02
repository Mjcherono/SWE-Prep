# CloudFront role: fundamentals notes

Simple notes for the four skill areas, framed around a CDN. Check AWS-specific details against the CloudFront documentation before quoting them as fact.

---

## 1. Networking and protocols

### What happens when a viewer opens a video (the big picture)
1. **DNS:** the browser looks up `video.example.com`, which points (CNAME) to a CloudFront name, and CloudFront's DNS answers with a nearby edge address.
2. **TCP:** connect to the edge (a 3-step "handshake").
3. **TLS:** agree on encryption, so the connection is HTTPS.
4. **HTTP:** ask for the file. The edge answers from cache (hit), or fetches it from the origin (miss).

Each step costs round trips. **A nearby edge makes every round trip short.** That's the main reason CDNs exist.

To see the time each step takes:
```
curl -o /dev/null -s -w "dns %{time_namelookup}  connect %{time_connect}  tls %{time_appconnect}  first byte %{time_starttransfer}  total %{time_total}\n" https://example.com/
```

### DNS
- **Lookup chain:** your device asks a **resolver** (your ISP's, or a public one). If the resolver doesn't have the answer cached, it asks a **root** server, then the **.com** server, then the domain's own **authoritative** server.
- **TTL:** how long an answer may be cached. A short TTL means traffic can be moved quickly; a long TTL means fewer lookups.
- **CNAME:** "this name is an alias of that name" (e.g. `video.example.com → d111.cloudfront.net`).
- **How a CDN picks the edge:** location-aware DNS answers (and/or anycast). The CDN sees the resolver's address, or part of the user's address via **EDNS Client Subnet**.

### TCP vs UDP
| | TCP | UDP |
|---|---|---|
| Setup | 3-way handshake (1 round trip) | none |
| Delivery | reliable and in order (resends lost packets) | no guarantees |
| Used by | HTTP/1.1, HTTP/2 | DNS, video calls, **QUIC (HTTP/3)** |

- **Slow start:** a new TCP connection starts slowly and speeds up. That's why **reusing connections** (keep-alive), both viewer-to-edge and edge-to-origin, matters so much.
- **Head-of-line blocking:** in TCP, one lost packet holds up everything behind it until it's resent.

### HTTP versions
| | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---|---|---|---|
| Runs on | TCP | TCP | **QUIC over UDP** |
| Many requests at once | one at a time per connection (browsers open ~6 connections) | many at once on **one** connection | many at once |
| Lost packet | blocks that connection | blocks **everything** on the connection (TCP level) | only blocks the one affected stream |
| Setup | TCP + TLS | TCP + TLS | combined: 1 round trip (0 on reconnect) |

HTTP/3 helps most on **poor mobile networks** (packet loss, switching between Wi-Fi and 4G).

### HTTP status codes a CDN engineer should know
| Code | Meaning | CDN example |
|---|---|---|
| 200 | OK | normal response |
| 206 | Partial Content | answer to a **Range** request (video chunks, resumable downloads) |
| 301 / 302 | redirect (permanent / temporary) | |
| 304 | Not Modified | "your cached copy is still good" (revalidation) |
| 403 | Forbidden | signed URL expired, geo-blocked |
| 404 | Not Found | can be cached briefly ("negative caching") |
| 429 | Too Many Requests | rate limited |
| 502 | Bad Gateway | the origin sent a bad response, or the connection to it failed |
| 503 | Service Unavailable | overloaded / load shedding |
| 504 | Gateway Timeout | the origin took too long |

### HTTP caching headers (very likely to come up)
- **`Cache-Control: max-age=60`**: browsers and CDNs may keep it for 60 seconds.
- **`s-maxage=300`**: a different time for shared caches (the CDN) only.
- **`no-cache`**: you may store it, but must check with the origin before using it.
- **`no-store`**: never store it (personal data).
- **`private`**: only the user's browser may store it, not the CDN.
- **`stale-while-revalidate=30`**: serve the old copy for up to 30 seconds while fetching a fresh one in the background (no waiting).
- **`stale-if-error=600`**: if the origin is failing, serve the old copy for up to 10 minutes.
- **`ETag` / `If-None-Match`** and **`Last-Modified` / `If-Modified-Since`**: revalidation. The CDN asks "has it changed?" and gets a tiny **304** instead of the whole file.
- **`Vary: Accept-Encoding`**: keep separate copies per value of that header (e.g. gzip vs brotli). Too many Vary values break the hit ratio.
- **`Range: bytes=0-999`**: ask for part of a file.
- **`Age`**: how long the response has been in the cache.

### TLS (the S in HTTPS)
- **Purpose:** encryption, and proof that the server is who it says it is (a **certificate** signed by a trusted authority).
- **TLS 1.3:** 1 round trip to set up (TLS 1.2 needed 2). **0-RTT** resumption sends data straight away on reconnect, but those first requests could be replayed, so only allow it for safe requests like GET.
- **SNI:** the client says which site it wants during the handshake, so one edge address can serve thousands of sites, each with its own certificate.
- **TLS termination at the edge:** the edge decrypts, so it can read the request and serve from cache. It then uses a separate (often long-lived, reused) encrypted connection to the origin.

---

## 2. Distributed systems and caching (CDN focus)

(The building blocks are in this folder: LRU/LFU, consistent hashing, load balancing, circuit breaker, retries, rate limiting.)

### CDN cache layers
```
Viewer → Edge location → Regional edge cache → Origin Shield (optional) → Origin
```
- Each layer that has the object saves a trip further back.
- **Origin Shield:** one extra layer that all regional caches go through, so the origin sees **one** request per object instead of one per region.
- **Key metrics:** **cache hit ratio** (share of requests served from cache) and **origin offload** (share of bytes the origin didn't have to send).

### The cache key
- What makes two requests "the same object": by default the URL. You can add query strings, headers or cookies.
- **Every extra part of the key splits the cache** and lowers the hit ratio. Include only what changes the response. A classic mistake is including a tracking query string or a session cookie, which gives every user their own copy.

### Invalidation (getting old content out)
1. **TTL:** let it expire on its own.
2. **Invalidation request:** tell the CDN to drop certain paths (CloudFront supports paths and wildcards). It takes time to reach every edge and is usually charged beyond a free allowance.
3. **Versioned file names** (`app.3f9a1c.js`, `seg_v2_42.ts`): best for files that change. A new name means a new object, so nothing old needs clearing and TTLs can be very long.

### Eviction
- **LRU:** throw out the least recently used. Simple, and adapts quickly to what's popular now.
- **LFU:** throw out the least often used. Protects long-term favourites, but old favourites can linger.
- Real caches often mix them, or protect objects that have been requested more than once, so a single big one-off download can't push out popular content.

### Thundering herd (a sudden spike, e.g. a live event starts)
| Problem | Fix |
|---|---|
| Thousands of viewers miss the same new object at once | **request collapsing**: one fetch to the origin, everyone else waits for it |
| A popular object expires and everyone reloads it at once | **stale-while-revalidate**; random variation in TTLs |
| Every region asks the origin at the same time | **Origin Shield** |
| Origin overloaded | **load shedding** (drop low-priority traffic first), **circuit breaker**, serve stale (**stale-if-error**) |
| Retries make it worse | **exponential backoff with jitter** and a **retry budget** |
| Known event | **pre-warm**: load the first content into caches before the start |

### Fault tolerance
- **Health checks** take failed servers out of rotation.
- **Origin failover:** a primary and a backup origin. If the primary fails, try the backup (CloudFront calls these origin groups).
- **Serve stale on error** rather than showing viewers an error.
- **Many edge locations:** if one fails, DNS or anycast sends users to the next nearest.

---

## 3. Streaming media fundamentals

### How video is delivered over plain HTTP
1. The video is cut into short **segments** (usually 2 to 6 seconds each).
2. Each segment is encoded at **several quality levels** (the "bitrate ladder", e.g. 240p, 480p, 720p, 1080p, 4K).
3. A **manifest** (playlist) lists the quality levels and the segments.
4. The player downloads the manifest, then fetches segments one after another, **choosing the quality for each segment**.

Because it's ordinary HTTP files, **any CDN can cache it**.

### HLS vs MPEG-DASH
| | HLS | MPEG-DASH |
|---|---|---|
| From | Apple | an open standard (MPEG) |
| Manifest | `.m3u8` (text playlist) | `.mpd` (XML) |
| Segments | MPEG-TS or fragmented MP4 | fragmented MP4 |
| Where | everywhere, required for Apple devices | widely used outside Apple |

**CMAF** is a shared segment format (fragmented MP4), so **one set of segments can serve both HLS and DASH**. That halves what the CDN must store and cache.

### Adaptive bitrate (ABR)
- The player measures download speed and how many seconds of video it has buffered.
- **Fast network, full buffer:** switch up to better quality.
- **Slow network, buffer draining:** switch down **before** the video stalls.
- Quality can change at every segment boundary.

### Live vs on demand (matters for caching)
| | Segments | Manifest |
|---|---|---|
| On demand (a film) | never change, cache for a long time | doesn't change, cache for a long time |
| **Live** | never change once made, cache for a long time | **updates every few seconds**, so a **very short TTL** (around one segment's length or less) |

At a live event, **everyone wants the newest segment at the same moment**. That's the thundering herd, and why request collapsing matters so much for video.

### Startup latency (time to first frame)
- **Start at a lower quality**, then step up once the buffer builds.
- **Small first segments.**
- **Make sure the first segments are cache hits** (pre-warm them for popular content).
- **Faster connection setup:** nearby edges, connection reuse, TLS 1.3, HTTP/3.

### Rebuffering (the spinning wheel)
- Happens when the buffer runs out because downloads are slower than playback.
- **Prevented by:** good ABR (switch down early), a reasonable buffer size, a high cache hit ratio (hits are fast and steady; origin fetches vary), and the edge being close to the viewer.

### Low latency for live
- Normal live HLS can be 20+ seconds behind real time (the player waits for several full segments).
- **Low-Latency HLS** (partial segments) and **low-latency DASH** (chunked transfer, sending a segment while it's still being made) bring this down to a few seconds.
- **Trade-off:** lower latency means a smaller buffer, so more risk of rebuffering.

### Video quality metrics
- startup time
- rebuffering ratio (time stalled / time watching)
- average bitrate delivered
- number of quality switches
- playback failures.

---

## 4. Linux and operations

### "This server is slow": where to look
A good method is **USE**: for each resource (CPU, memory, disk, network), check **U**tilisation, **S**aturation (work queuing up) and **E**rrors.

| Question | Commands |
|---|---|
| Overall picture | `uptime` (load average), `top` / `htop` |
| CPU | `top`, `mpstat -P ALL 1`, `vmstat 1` (the `r` column is the run queue) |
| Memory | `free -m`, `vmstat 1` (the `si`/`so` columns mean swapping, which is bad) |
| Disk | `iostat -x 1` (`%util`, `await`), `df -h` (space), `df -i` (inodes) |
| Network | `ss -s`, `ss -tan` (connection states), `sar -n DEV 1`, `netstat -s` (retransmits) |
| A specific process | `pidstat 1`, `lsof -p PID` (open files and sockets), `strace -p PID` (system calls) |
| Where CPU time goes | `perf top`, `perf record` (then flame graphs) |
| Logs | `journalctl -u service`, `dmesg -T` (kernel: out-of-memory kills, disk errors) |
| Network checks | `dig` (DNS), `curl -w ...` (timing per step), `tcpdump` (raw packets), `mtr` (route and loss) |

**Common CDN-server findings:**
- **too many open files:** raise the limit (`ulimit -n`)
- **many TIME_WAIT connections:** reuse connections
- **disk I/O saturation:** cache disks are full or busy
- **retransmits:** network loss
- **CPU busy with TLS:** offload or reuse sessions.

### Metrics and monitoring
- **For services, RED:** **R**ate (requests per second), **E**rrors (5xx rate), **D**uration (latency).
- **Use percentiles, not averages:** p50 shows the typical case; **p99** shows the slowest 1%, which at CDN scale is millions of requests. An average hides problems.
- **CDN-specific:** cache hit ratio, origin offload, time to first byte, 4xx/5xx rates per edge, origin latency.
- **Alarms** should be on what users feel (error rate, latency), with dashboards for drilling down.

### CI/CD (how code reaches production safely)
1. **CI:** every change is built and tested automatically (unit tests, then integration tests).
2. **CD, in stages:** deploy to a small part first. One server, then one location, then one region, then everywhere.
3. **Canary / one-box:** a small slice of real traffic tests the new version.
4. **Automatic rollback:** if alarms fire (errors or latency up), the deployment stops and rolls back without waiting for a person.
5. **Config changes are deployments too:** a bad configuration pushed everywhere at once can break things as badly as bad code, so roll it out in stages as well.

For a global CDN, staged rollouts matter even more: one bad change pushed to every edge at once can affect the whole service.

---

## One-line answers worth having ready
- **Why a CDN is fast:** short round trips to a nearby edge, connection reuse and cache hits.
- **How to make content cacheable:** the right `Cache-Control`, a small cache key and versioned file names.
- **Live event spike:** request collapsing, Origin Shield, stale-while-revalidate, pre-warming and load shedding.
- **Video startup is slow:** start at a low bitrate, use small first segments, make sure they're cache hits, and use HTTP/3 and TLS 1.3.
- **Debugging a slow server:** the USE method; `top`, `vmstat`, `iostat`, `ss`; then `perf` for CPU.
- **Safe deploys:** staged rollout, canary and automatic rollback on alarms.
