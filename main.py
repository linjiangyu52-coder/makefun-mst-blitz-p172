"""Minimum spanning tree weight, exact, for one graph per run.

Reads the single file in /input, writes the answer to the matching
file in /output: the total weight of a minimum spanning tree, or -1
when the graph is not connected.

Shape-adaptive Kruskal, built around three observations about the
test shapes (sparse, dense, many equal weights, disconnected):

  * Parsing is all C-level work: the bytes are split and converted
    with map(int, ...), then de-interleaved into three parallel
    lists (us, vs, ws) by slicing.  No per-line Python loop.
  * A coverage precheck unions the endpoint sets at C speed.  A
    vertex touched by no edge settles the answer as -1 before any
    sorting -- the disconnected-by-one-vertex shape never pays for
    an ordering it does not need.
  * Edges are ordered by an index sort keyed on the weight list,
    so equal weights cost one key extraction per edge and no tuple
    comparisons.  Then the component tracker adapts to the shape:
    dense graphs (many edges per vertex, most edges rejected) use
    explicit component labels with small-to-large member lists,
    where testing an edge is two list lookups and an accepted edge
    relabels the smaller side (each vertex moves O(log n) times);
    sparse graphs use union-find with path halving and union by
    size, which wins when almost every edge is accepted.

Weights stay exact Python integers end to end (0 <= w < 2**62 and
the total may pass 2**63); nothing is ever converted to float.
Loops are harmless: both ends share a label/root, so they are
rejected like any cycle edge.  The scan stops the moment n - 1
edges are accepted; running out of edges first means -1.
"""

import os


def _label_merge(n, us, vs, ws, order):
    """Kruskal with explicit labels; best when most edges reject."""
    label = list(range(n))
    members = [[i] for i in range(n)]
    need = n - 1
    taken = 0
    total = 0
    for ei in order:
        la = label[us[ei]]
        lb = label[vs[ei]]
        if la == lb:
            continue
        small = members[lb]
        big = members[la]
        if len(big) < len(small):
            la, lb = lb, la
            big, small = small, big
        for x in small:
            label[x] = la
        big.extend(small)
        members[lb] = []
        total += ws[ei]
        taken += 1
        if taken == need:
            return total
    return -1


def _union_find(n, us, vs, ws, order):
    """Kruskal with path halving; best when most edges accept."""
    parent = list(range(n))
    size = [1] * n
    need = n - 1
    taken = 0
    total = 0
    for ei in order:
        a = us[ei]
        b = vs[ei]
        ra = a
        while parent[ra] != ra:
            parent[ra] = parent[parent[ra]]
            ra = parent[ra]
        rb = b
        while parent[rb] != rb:
            parent[rb] = parent[parent[rb]]
            rb = parent[rb]
        if ra == rb:
            continue
        if size[ra] < size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        size[ra] += size[rb]
        total += ws[ei]
        taken += 1
        if taken == need:
            return total
    return -1


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return -1
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    del nums
    if len(set(us) | set(vs)) < n:
        return -1
    order = sorted(range(m), key=ws.__getitem__)
    if m > 3 * n:
        return _label_merge(n, us, vs, ws, order)
    return _union_find(n, us, vs, ws, order)


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + out, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
