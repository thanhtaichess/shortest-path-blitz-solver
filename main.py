"""Shortest Path Blitz solver.

Reads the single case file in /input, answers every shortest-path query
exactly (integer weights, possibly zero, answers may exceed 2**53), and
writes one answer per line to /output/<id>.out.

Strategy: group queries by source, then run one heapq Dijkstra per distinct
source, stopping as soon as every target of that source has been settled
(popped from the heap). Total work is bounded by the summed reach of the
distinct sources, not by N * Q. Distances live in one reusable list guarded
by a per-run stamp array, so many-source cases never pay an O(N) reset.
"""

import os
from heapq import heappop, heappush

# The grader mounts the case at /input and /output and also names those
# mounts in the environment; the environment wins so the same program runs
# under every driver the kit grades with.
IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    name = os.listdir(IN_DIR)[0]
    with open(os.path.join(IN_DIR, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    n, m, q = nums[0], nums[1], nums[2]
    ans = ["-1"] * q

    ebase = 3
    qbase = 3 + 3 * m

    if m == 0:
        # No edges: only s == t queries can be answered, with 0.
        for i in range(q):
            if nums[qbase + 2 * i] == nums[qbase + 2 * i + 1]:
                ans[i] = "0"
        _write(name, ans)
        return

    # Adjacency: one list of (head, weight) pairs per node.
    adj = [[] for _ in range(n)]
    for k in range(ebase, qbase, 3):
        adj[nums[k]].append((nums[k + 1], nums[k + 2]))

    # Group query indices by source, then by target (repeats collapse).
    groups = {}
    for i in range(q):
        s = nums[qbase + 2 * i]
        t = nums[qbase + 2 * i + 1]
        if s == t:
            ans[i] = "0"
            continue
        by_target = groups.get(s)
        if by_target is None:
            groups[s] = by_target = {}
        bucket = by_target.get(t)
        if bucket is None:
            by_target[t] = [i]
        else:
            bucket.append(i)

    dist = [0] * n
    stamp = [0] * n
    mark = 0
    for s, targets in groups.items():
        mark += 1
        remaining = len(targets)
        dist[s] = 0
        stamp[s] = mark
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue  # stale heap entry; u's distance already improved
            bucket = targets.get(u)
            if bucket is not None:
                text = str(d)
                for i in bucket:
                    ans[i] = text
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != mark:
                    stamp[v] = mark
                    dist[v] = nd
                    heappush(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))

    _write(name, ans)


def _write(name, ans):
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(OUT_DIR, out_name), "w") as fh:
        fh.write("\n".join(ans))
        fh.write("\n")


main()
