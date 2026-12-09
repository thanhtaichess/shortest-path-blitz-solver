# Shortest Path Blitz Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/thanhtaichess/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/thanhtaichess/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6).

## What it does

`main.py` (Python 3.13, standard library only) reads the single case file in
`/input` and writes one answer per query to `/output/<id>.out`: the exact
integer weight of the shortest directed path from `s` to `t`, or `-1` when
`t` is unreachable. Weights may be zero (zero cycles included) and answers
may exceed 2^53, so all arithmetic is exact integer arithmetic.

## How it works

- The whole input is parsed in one pass over the raw bytes.
- Queries are grouped by source (repeated pairs collapse, `s == t` answers
  0 immediately), and one `heapq` Dijkstra runs per distinct source,
  stopping as soon as every target of that source has been settled — a
  target's distance is final when it is popped from the heap, never when
  first relaxed. Total work is bounded by the summed reach of the distinct
  sources (at most 160,000 per test), not by N × Q.
- Distances live in one reusable list guarded by a per-run stamp array, so
  many-source cases never pay an O(N) reset per source.
- The empty-graph case (M = 0) is answered directly without building any
  graph structure.

Local verification: the kit's `grade-local` scores 100/100 on the four
public examples; an independent Bellman–Ford fuzz harness matches on 100%
of 650 random cases (19,734 queries) covering zero weights, zero cycles,
self-loops, parallel edges, unreachable pairs and repeated queries; and
benchmarks shaped like the hidden tests run 6–20× inside their time caps.
