[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/daviddika/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/daviddika/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz: Fastest Solver Wins

A Python 3.13 program (`main.py`, standard library only, no network)
that reads one undirected weighted graph and writes the exact total
weight of its minimum spanning tree, or `-1` when the graph is not
connected.

## Input / output

The kit's `competition.yaml` wins over the listing brief on the channel:
for each test the program reads the case from `/input/<id>.in` (the only
file in `/input`) and writes its answer to `/output/<id>.out`. When
`/input` holds no case file it falls back to reading stdin and writing
stdout, so the brief's stdin/stdout channel also works. The kit's local
process driver exposes the same mounts through `MAKEFUN_INPUT_DIR` and
`MAKEFUN_OUTPUT_DIR` env vars instead of literal `/input` and `/output`;
those are honoured first.

- First line: `n m` — vertex count, edge count.
- Then `m` lines `u v w`: an undirected edge between vertices `u` and
  `v` (0-based) of weight `w`, `0 <= w < 2**62`.
- Loops (`u == v`) never join a tree; repeated edges are kept as
  separate edges; equal weights are common.
- `n >= 1`; a one-vertex graph is connected and its answer is `0`.

Output is one line: the exact MST total weight (it can pass 2**63, so
plain Python ints throughout — no floats anywhere), or `-1` when no
spanning tree exists.

## Algorithm

Kruskal with an iterative union-find (path halving + union by size),
stopping the moment `n - 1` edges are taken. Parsing is one C-speed
`data.split()` + `map(int, ...)`, and edges are built and sorted with
`zip` + `sorted` on `(weight, u, v)` tuples.

## Speed (local, Python 3.13.18 on this shared VM, fresh process per run)

| Case | Size | Cold wall, 3 fresh runs |
| --- | --- | --- |
| Practice test `p1-practice` | 17,600 vertices, 50,600 edges | 0.116–0.149 s |
| Sparse near-limit | 50,000 vertices, 100,000 edges | 0.233–0.259 s |
| Dense | 390 vertices, 77,865 edges | 0.125–0.127 s |
| Many equal weights | 27,720 vertices, 87,120 edges | 0.144–0.157 s |
| Long chain | 49,800 vertices, 59,001 edges | 0.122–0.126 s |
| Star | 39,600 vertices, 58,079 edges | 0.121–0.130 s |
| Disconnected | 49,800 vertices, 59,000 edges | 0.122–0.125 s |
| Zeros and giants | 21,120 vertices, 60,720 edges | 0.112–0.113 s |

Hidden-test caps are 1.05–1.28 s wall (Python start included). The
slowest cold run measured here, 0.259 s on the sparse near-limit graph,
is 25% of the tightest 1.05 s cap — well under the ~70% budget — and
the graders' reference program runs 0.23–0.32 s on the same hidden tests.

## Verification

All 7 public examples pass byte-identical to the kit's reference
outputs, and the solver agrees with an independent Prim's-algorithm
reference on 400 random graphs (small, dense, sparse, many equal
weights, disconnected, single vertex, self-loops, multi-edges, weights
near 2**62) plus max-size stress graphs.
