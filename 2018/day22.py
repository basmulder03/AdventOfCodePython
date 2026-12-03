import re
from heapq import heappop, heappush


def _cave(input_data, width, height):
    """Return the region types for 0..width x 0..height."""
    depth, tx, ty = map(int, re.findall(r"\d+", input_data))
    erosion = []
    for y in range(height + 1):
        row = []
        for x in range(width + 1):
            if (x, y) in ((0, 0), (tx, ty)):
                index = 0
            elif y == 0:
                index = x * 16807
            elif x == 0:
                index = y * 48271
            else:
                index = row[x - 1] * erosion[y - 1][x]
            row.append((index + depth) % 20183)
        erosion.append(row)
    return [[level % 3 for level in row] for row in erosion], (tx, ty)


def solve_part_1(input_data: str) -> int:
    _, tx, ty = map(int, re.findall(r"\d+", input_data))
    types, _ = _cave(input_data, tx, ty)
    return sum(map(sum, types))


def solve_part_2(input_data: str) -> int:
    _, tx, ty = map(int, re.findall(r"\d+", input_data))
    # Generous margin to allow for detours past the target
    width, height = tx + 100, ty + 100
    types, target = _cave(input_data, width, height)
    # Tools: 0 neither, 1 torch, 2 climbing gear; a tool is unusable in the type equal to it
    start = (0, 0, 1)
    best = {start: 0}
    queue = [(0, start)]
    while queue:
        time, state = heappop(queue)
        x, y, tool = state
        if state == (*target, 1):
            return time
        if time > best[state]:
            continue
        moves = [(time + 7, (x, y, 3 - tool - types[y][x]))]
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx <= width and 0 <= ny <= height and types[ny][nx] != tool:
                moves.append((time + 1, (nx, ny, tool)))
        for new_time, new_state in moves:
            if new_time < best.get(new_state, float("inf")):
                best[new_state] = new_time
                heappush(queue, (new_time, new_state))
