from collections import deque
from typing import Any

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRS = (UP, DOWN, LEFT, RIGHT)
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

SHAPES = {
    "|": frozenset({UP, DOWN}),
    "-": frozenset({LEFT, RIGHT}),
    "F": frozenset({DOWN, RIGHT}),
    "7": frozenset({DOWN, LEFT}),
    "L": frozenset({UP, RIGHT}),
    "J": frozenset({UP, LEFT}),
}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
NO_CONNECTIONS = frozenset()


def _initial_candidates(grid):
    return [
        [set() if c == "#" else ({c} if c in SHAPES else set(SHAPES)) for c in row]
        for row in grid
    ]


def _propagate(grid, cand, dirty=None):
    h, w = len(grid), len(grid[0])

    def conns(r, c):
        if not (0 <= r < h and 0 <= c < w) or grid[r][c] == "#":
            return [NO_CONNECTIONS]
        return [SHAPES[s] for s in cand[r][c]]

    def revise(r, c):
        changed = False
        for shape in list(cand[r][c]):
            for d in DIRS:
                wants = d in SHAPES[shape]
                if not any(
                    (OPPOSITE[d] in n) == wants for n in conns(r + d[0], c + d[1])
                ):
                    cand[r][c].discard(shape)
                    changed = True
                    break
        return changed

    if dirty is None:
        dirty = [(r, c) for r in range(h) for c in range(w) if grid[r][c] != "#"]
    queue = deque(dirty)
    queued = set(queue)
    while queue:
        r, c = queue.popleft()
        queued.discard((r, c))
        if revise(r, c):
            if not cand[r][c]:
                return False
            for d in DIRS:
                n = (r + d[0], c + d[1])
                if 0 <= n[0] < h and 0 <= n[1] < w and grid[n[0]][n[1]] != "#" and n not in queued:
                    queued.add(n)
                    queue.append(n)
    return True


def _print_time(cand) -> int:
    total = 0
    for r, row in enumerate(cand):
        for c, shapes in enumerate(row):
            if len(shapes) == 1:
                (shape,) = shapes
                total += COST[shape] * (1 + r + 1000 * c)
    return total


def solve_part_1(input_data: str) -> Any:
    grid = input_data.strip().splitlines()
    cand = _initial_candidates(grid)
    _propagate(grid, cand)
    return _print_time(cand)


class _LoopSolver:

    def __init__(self, grid):
        self.h, self.w = h, w = len(grid), len(grid[0])
        n = h * w
        self.grid = grid
        open_ = [ch != "#" for row in grid for ch in row]
        self.total = sum(open_)
        self.adj = [[] for _ in range(n)]
        self.ends = [(u, u) for u in range(n)]
        e = [0] * (2 * n)
        for u in range(n):
            if not open_[u]:
                continue
            r, c = divmod(u, w)
            for edge, v, d in (
                (2 * u, u + 1, RIGHT) if c + 1 < w else (None, None, None),
                (2 * u + 1, u + w, DOWN) if r + 1 < h else (None, None, None),
                (2 * (u - 1), u - 1, LEFT) if c > 0 else (None, None, None),
                (2 * (u - w) + 1, u - w, UP) if r > 0 else (None, None, None),
            ):
                if edge is not None and open_[v]:
                    self.adj[u].append((edge, v, d))
                    e[edge] = -1
        self.e = e
        self.yes = [0] * n
        self.unk = [len(a) for a in self.adj]
        self.end = list(range(n))
        self.size = [1] * n
        self.queue = list(u for u in range(n) if open_[u])

    def copy(self):
        o = object.__new__(_LoopSolver)
        o.__dict__.update(self.__dict__)
        for name in ("e", "yes", "unk", "end", "size"):
            setattr(o, name, getattr(self, name)[:])
        o.queue = []
        return o

    def _edge_ends(self, edge):
        u = edge >> 1
        return (u, u + 1) if not edge & 1 else (u, u + self.w)

    def set_edge(self, edge, val):
        cur = self.e[edge]
        if cur != -1:
            return cur == val
        self.e[edge] = val
        u, v = self._edge_ends(edge)
        self.unk[u] -= 1
        self.unk[v] -= 1
        self.queue.append(u)
        self.queue.append(v)
        if val == 0:
            return True
        self.yes[u] += 1
        self.yes[v] += 1
        end, size = self.end, self.size
        a, b = end[u], end[v]
        if a == v:
            return size[a] == self.total
        new_size = size[a] + size[b]
        end[a], end[b] = b, a
        size[a] = size[b] = new_size
        if new_size < self.total:
            for edge2, nb, _ in self.adj[a]:
                if nb == b and self.e[edge2] == -1:
                    if not self.set_edge(edge2, 0):
                        return False
        return True

    def propagate(self):
        e, yes, unk, adj, queue = self.e, self.yes, self.unk, self.adj, self.queue
        while queue:
            u = queue.pop()
            y, k = yes[u], unk[u]
            if y > 2 or y + k < 2:
                return False
            if k and (y == 2 or y + k == 2):
                val = 0 if y == 2 else 1
                for edge, _, _ in adj[u]:
                    if e[edge] == -1 and not self.set_edge(edge, val):
                        return False
        return True

    def apply_known(self):
        for u in range(self.h * self.w):
            r, c = divmod(u, self.w)
            shape = SHAPES.get(self.grid[r][c])
            if shape is None:
                continue
            for edge, _, d in self.adj[u]:
                if not self.set_edge(edge, 1 if d in shape else 0):
                    return False
            if any(d not in {x[2] for x in self.adj[u]} for d in shape):
                return False
        return True

    def solve(self):
        if not self.propagate():
            return None
        try:
            edge = self.e.index(-1)
        except ValueError:
            return self
        for val in (1, 0):
            trial = self.copy()
            if trial.set_edge(edge, val) and trial.propagate():
                found = trial.solve()
                if found is not None:
                    return found
        return None

    def print_time(self):
        total = 0
        for u in range(self.h * self.w):
            if not self.adj[u]:
                continue
            r, c = divmod(u, self.w)
            dirs = frozenset(d for edge, _, d in self.adj[u] if self.e[edge] == 1)
            shape = next(k for k, v in SHAPES.items() if v == dirs)
            total += COST[shape] * (1 + r + 1000 * c)
        return total


def solve_part_2(input_data: str) -> Any:
    grid = input_data.strip().splitlines()
    solver = _LoopSolver(grid)
    if not solver.apply_known():
        return None
    solved = solver.solve()
    return solved.print_time() if solved else None
