from collections import defaultdict, deque
from itertools import product
from math import isqrt
from typing import Any


def _graph(input_data: str) -> dict[int, set[int]]:
    g: dict[int, set[int]] = defaultdict(set)
    for line in input_data.strip().splitlines():
        a, rest = line.split("-")
        for b in map(int, rest.split(",")):
            g[int(a)].add(b)
            g[b].add(int(a))
    return g


def _bfs(g: dict[int, set[int]], start: int) -> dict[int, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        n = queue.popleft()
        for m in g[n]:
            if m not in dist:
                dist[m] = dist[n] + 1
                queue.append(m)
    return dist


def _layout(g: dict[int, set[int]]) -> tuple[dict[int, tuple[int, int]], int]:
    k = isqrt(len(g))
    corner = next(n for n in g if len(g[n]) == 2)
    da = _bfs(g, corner)
    other = next(n for n in g if len(g[n]) == 2 and da[n] == k - 1)
    db = _bfs(g, other)
    return {n: ((da[n] - db[n] + k - 1) // 2, (da[n] + db[n] - (k - 1)) // 2) for n in g}, k


def solve_part_1(input_data: str) -> Any:
    pos, k = _layout(_graph(input_data))
    mid = (k - 1) // 2
    return next(n for n, p in pos.items() if p == (mid, mid))


def _solve_2(input_data: str, anchors: dict[int, tuple[int, int]], target: int) -> tuple[int, int]:
    pos, _ = _layout(_graph(input_data))
    (first, (fx, fy)), *rest = anchors.items()
    for swap, sx, sy in product((False, True), (1, -1), (1, -1)):
        def place(n: int) -> tuple[int, int]:
            x, y = pos[n]
            if swap:
                x, y = y, x
            return sx * x, sy * y
        ox, oy = place(first)
        tx, ty = fx - ox, fy - oy
        if all((place(n)[0] + tx, place(n)[1] + ty) == want for n, want in rest):
            x, y = place(target)
            return x + tx, y + ty
    raise ValueError("no orientation matches the anchors")


def solve_part_2(input_data: str) -> Any:
    x, y = _solve_2(input_data, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026)
    return f"{x},{y}"
