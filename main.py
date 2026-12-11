"""Minimum Spanning Tree Blitz: fastest exact solver.

Reads one undirected weighted graph and writes the exact total weight of
its minimum spanning tree, or -1 when the graph is not connected.

Grading channel (the kit's competition.yaml wins over the listing brief):
for each test the program reads the case from /input/<id>.in (the only
file in /input) and writes its answer to /output/<id>.out. When /input
holds no case file it falls back to reading stdin and writing stdout, so
the brief's stdin/stdout channel also works. The kit's local process
driver exposes the same mounts through MAKEFUN_INPUT_DIR and
MAKEFUN_OUTPUT_DIR instead of literal /input and /output; those env
vars are honoured first.

Input: first line n m; then exactly m lines u v w, an undirected edge
between vertices u and v (0-based) of weight w, 0 <= w < 2**62. Loops
(u == v) never join a tree; repeated edges are kept as separate edges.
n >= 1; a one-vertex graph is connected and its answer is 0.

Output: one line, the exact MST total weight (it can pass 2**63, so
plain Python ints throughout -- no floats anywhere), or -1 when no
spanning tree exists.

Speed design (reference on the graders: 0.23-0.32 s wall per hidden
test, caps 1.05-1.28 s, Python start included):
  * one C-speed parse: data.split() + map(int, ...) over the whole input;
  * edges built and sorted with zip + sorted on (weight, u, v) tuples,
    which runs in C for the most part;
  * Kruskal with an iterative union-find (path halving + union by size),
    inlined in the main loop with locals bound, stopping the moment
    n - 1 edges are taken;
  * m == 0 / n == 1 fast paths before any allocation.
"""
import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return "0\n"
    m = nums[1]
    if m == 0:
        return "-1\n"
    # nums layout: n, m, then m triples (u, v, w).
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    if taken != need:
        return "-1\n"
    return str(total) + "\n"


def main():
    # The server's sandbox mounts the case at /input and /output; the
    # kit's local process driver exposes the same mounts through env
    # vars instead (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR). Honour the
    # env vars first, then the literal paths, then stdin/stdout.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_path = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = in_dir.rstrip("/") + "/" + name
            out_path = out_dir.rstrip("/") + "/" + name[:-3] + ".out"
            break
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        text = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(text.encode())
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve(data))


if __name__ == "__main__":
    main()
