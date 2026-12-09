#!/usr/bin/env python3
"""64-Maze Blitz solver — fastest pure-Python BFS, stdlib only.

Input (stdin mode):
    T
    R C
    R rows of '#', '.', 'S', 'E'      (repeated T times)

Output (stdout): one line per maze — shortest 4-direction steps
S -> E, or -1 if unreachable.

File mode: if stdin is empty / a TTY, read every *.in in /input/
and write the matching *.out in /output/ (no hardcoded file ids).

Optimisation notes
- Grid is padded with a '#' border, so neighbour checks need no
  row/column or modulo test — only a wall test.
- BFS queue is a plain list with a head index (list.append is C-fast,
  avoids deque.popleft overhead).
- dist is a plain list of ints; -1 = unvisited.
- Parsing uses bytes.split() (C-fast) and bytes.find (C-fast).
- Fast I/O: sys.stdin.buffer.read() / sys.stdout.write().
"""

import glob
import os
import sys

WALL = 35  # ord('#')


def bfs(rows, R, C):
    """Shortest path in one maze. rows: list[bytes], each len C."""
    W = C + 2
    Np = W * (R + 2)
    # Padded grid, filled with '#'.
    grid = bytearray(b'#' * Np)
    start = -1
    target = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        si = row.find(b'S')
        if si != -1:
            start = base + si
        ei = row.find(b'E')
        if ei != -1:
            target = base + ei

    if start < 0 or target < 0:
        return -1
    if start == target:
        return 0

    dist = [-1] * Np
    dist[start] = 0
    q = [start]
    head = 0
    # Local bindings — the hot loop.
    _dist = dist
    _grid = grid
    _q = q
    _append = q.append
    _W = W
    _target = target

    while head < len(_q):
        u = _q[head]
        head += 1
        du = _dist[u] + 1

        # Left
        v = u - 1
        if _dist[v] == -1 and _grid[v] != WALL:
            if v == _target:
                return du
            _dist[v] = du
            _append(v)
        # Right
        v = u + 1
        if _dist[v] == -1 and _grid[v] != WALL:
            if v == _target:
                return du
            _dist[v] = du
            _append(v)
        # Up
        v = u - _W
        if _dist[v] == -1 and _grid[v] != WALL:
            if v == _target:
                return du
            _dist[v] = du
            _append(v)
        # Down
        v = u + _W
        if _dist[v] == -1 and _grid[v] != WALL:
            if v == _target:
                return du
            _dist[v] = du
            _append(v)

    return -1


def solve_all(data):
    """Parse a whole input blob, return list[str] answers."""
    tokens = data.split()
    if not tokens:
        return []
    t = int(tokens[0])
    idx = 1
    out = []
    ntok = len(tokens)
    for _ in range(t):
        if idx + 1 >= ntok:
            break
        R = int(tokens[idx])
        C = int(tokens[idx + 1])
        idx += 2
        rows = []
        for _r in range(R):
            s = b''
            # Concatenate tokens until a full row is assembled.
            # Handles both contiguous rows ("....#") and
            # space-separated rows (". . . . #").
            while len(s) < C and idx < ntok:
                s += tokens[idx]
                idx += 1
            rows.append(s[:C])
        out.append(str(bfs(rows, R, C)))
    return out


def file_mode():
    in_dir = "/input"
    out_dir = "/output"
    if not os.path.isdir(in_dir):
        return
    os.makedirs(out_dir, exist_ok=True)
    for in_path in sorted(glob.glob(os.path.join(in_dir, "*.in"))):
        name = os.path.basename(in_path)
        base = name[:-3] if name.endswith(".in") else name
        out_path = os.path.join(out_dir, base + ".out")
        with open(in_path, "rb") as f:
            data = f.read()
        results = solve_all(data)
        with open(out_path, "w") as f:
            if results:
                f.write("\n".join(results) + "\n")


def main():
    if sys.stdin.isatty():
        data = b''
    else:
        data = sys.stdin.buffer.read()
    if not data:
        file_mode()
        return
    results = solve_all(data)
    if results:
        sys.stdout.write("\n".join(results) + "\n")


if __name__ == "__main__":
    main()
