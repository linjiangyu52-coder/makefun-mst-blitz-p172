# Shape-Adaptive Kruskal MST Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/linjiangyu52-coder/makefun-mst-blitz-p172/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/linjiangyu52-coder/makefun-mst-blitz-p172/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun competition
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads the single graph
file in `/input` and writes the exact minimum spanning tree weight —
or `-1` when the graph is not connected — to the matching file in
`/output`.

## Approach

- **C-level parsing**: the input bytes are split and converted with
  `map(int, ...)`, then de-interleaved into three parallel lists
  (endpoints and weights) by slicing. No per-line Python loop.
- **Coverage precheck**: the union of the endpoint sets is built at
  C speed; a vertex touched by no edge settles the answer as `-1`
  before any sorting happens.
- **Index sort**: edges are ordered by `sorted(range(m),
  key=ws.__getitem__)`, so equal weights cost one key extraction per
  edge and no tuple comparisons.
- **Shape-adaptive components**: dense graphs (most edges rejected)
  use explicit component labels with small-to-large member lists —
  testing an edge is two list lookups, and each vertex changes label
  O(log n) times. Sparse graphs (most edges accepted) use union-find
  with path halving and union by size.
- **Exact integers** throughout: weights run to 2^62 - 1 and the
  total may pass 2^63; nothing is ever converted to float.

The scan stops as soon as n - 1 edges are accepted; running out of
edges first means the graph is disconnected.

## License

MIT — see [LICENSE](LICENSE).
