import re
from heapq import heappop, heappush


def _bots(input_data):
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in input_data.splitlines()]


def solve_part_1(input_data: str) -> int:
    bots = _bots(input_data)
    x, y, z, r = max(bots, key=lambda b: b[3])
    return sum(abs(x - a) + abs(y - b) + abs(z - c) <= r for a, b, c, _ in bots)


def _reaching(bots, corner, size):
    """Count bots whose range touches the cube."""
    count = 0
    for *position, r in bots:
        gap = sum(max(low - p, 0, p - (low + size - 1)) for p, low in zip(position, corner))
        count += gap <= r
    return count


def solve_part_2(input_data: str) -> int:
    bots = _bots(input_data)
    size = 1
    while size <= max(abs(v) for bot in bots for v in bot):
        size *= 2

    def entry(corner, size):
        distance = sum(max(low, 0, -(low + size - 1)) for low in corner)
        return -_reaching(bots, corner, size), distance, size, corner

    # Best-first search over an octree: most bots, then closest to the origin
    queue = [entry((-size, -size, -size), size * 2)]
    while queue:
        _, distance, size, (x, y, z) = heappop(queue)
        if size == 1:
            return distance
        half = size // 2
        for dx in (0, half):
            for dy in (0, half):
                for dz in (0, half):
                    heappush(queue, entry((x + dx, y + dy, z + dz), half))
