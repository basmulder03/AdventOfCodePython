from collections import deque
from itertools import combinations
from math import prod
from typing import Any

import numpy as np


def _steps_to_shelter(grid: list[str], start: tuple[int, int]) -> int:
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        (r, c), steps = queue.popleft()
        if grid[r][c] == "S":
            return steps
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if grid[nr][nc] != "#" and (nr, nc) not in seen:
                seen.add((nr, nc))
                queue.append(((nr, nc), steps + 1))
    raise ValueError(f"No shelter reachable from {start}")


def _region_instructions(region: str) -> int:
    grid = region.splitlines()
    return sum(
        _steps_to_shelter(grid, (r, c))
        for r, row in enumerate(grid)
        for c, tile in enumerate(row)
        if tile == "@"
    )


def solve_part_1(input_data: str) -> Any:
    return prod(map(_region_instructions, input_data.strip().split("\n\n")))


def _robot_area(grid: list[str], start: tuple[int, int]) -> tuple[list[list[int]], int]:
    tiles = [start]
    ids = {start: 0}
    for r, c in tiles:
        for tile in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if grid[tile[0]][tile[1]] != "#" and tile not in ids:
                ids[tile] = len(tiles)
                tiles.append(tile)

    moves = [
        [ids.get((r + dr, c + dc), i) for i, (r, c) in enumerate(tiles)]
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
    ]
    shelter = next(i for i, (r, c) in enumerate(tiles) if grid[r][c] == "S")
    return moves, shelter


def _pair_distances(a, b) -> list[float]:
    (moves_a, shelter_a), (moves_b, shelter_b) = a, b
    size_a, size_b = len(moves_a[0]), len(moves_b[0])

    previous = [[] for _ in range(size_a * size_b)]
    for move_a, move_b in zip(moves_a, moves_b):
        for i in range(size_a):
            for j in range(size_b):
                previous[move_a[i] * size_b + move_b[j]].append(i * size_b + j)

    goal = shelter_a * size_b + shelter_b
    distances = [float("inf")] * (size_a * size_b)
    distances[goal] = 0
    queue = deque([goal])
    while queue:
        state = queue.popleft()
        for before in previous[state]:
            if distances[before] == float("inf"):
                distances[before] = distances[state] + 1
                queue.append(before)
    return distances


def _two_robot_instructions(a, b) -> int:
    (moves_a, shelter_a), (moves_b, shelter_b) = a, b
    size_b = len(moves_b[0])
    moves_a, moves_b = np.array(moves_a) * size_b, np.array(moves_b)
    goal = shelter_a * size_b + shelter_b

    seen = np.zeros(moves_a.shape[1] * size_b, dtype=bool)
    seen[0] = True
    ring = np.array([0])
    steps = 0
    while ring.size:
        if seen[goal]:
            return steps
        i, j = np.divmod(ring, size_b)
        found = []
        for move_a, move_b in zip(moves_a, moves_b):
            after = move_a[i] + move_b[j]
            after = np.unique(after[~seen[after]])
            seen[after] = True
            found.append(after)
        ring = np.concatenate(found)
        steps += 1
    raise ValueError("The robots can never all be in a shelter at once")


def _broadcast_instructions(region: str) -> int:
    grid = region.splitlines()
    robots = [
        _robot_area(grid, (r, c))
        for r, row in enumerate(grid)
        for c, tile in enumerate(row)
        if tile == "@"
    ]
    if len(robots) == 2:
        return _two_robot_instructions(*robots)

    pairs = [
        (i, j, len(robots[j][0][0]), _pair_distances(robots[i], robots[j]))
        for i, j in combinations(range(len(robots)), 2)
    ]

    def estimate(state):
        return max(table[state[i] * size + state[j]] for i, j, size, table in pairs)

    start = (0,) * len(robots)
    goal = tuple(shelter for _, shelter in robots)
    steps = {start: 0}
    total = estimate(start)
    buckets = {total: [start]}
    while buckets:
        if not buckets.get(total):
            buckets.pop(total, None)
            total += 1
            continue
        state = buckets[total].pop()
        if state == goal:
            return steps[state]
        taken = steps[state] + 1
        for direction in range(4):
            after = tuple(moves[direction][p] for (moves, _), p in zip(robots, state))
            if after not in steps or taken < steps[after]:
                priority = taken + estimate(after)
                if priority != float("inf"):
                    steps[after] = taken
                    buckets.setdefault(priority, []).append(after)
    raise ValueError("The robots can never all be in a shelter at once")


def solve_part_2(input_data: str) -> Any:
    return prod(map(_broadcast_instructions, input_data.strip().split("\n\n")))
