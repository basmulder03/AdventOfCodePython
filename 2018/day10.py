import re


def _align(input_data):
    """Return (seconds, rows) for the moment the points are closest together."""
    points = [tuple(map(int, re.findall(r"-?\d+", line))) for line in input_data.splitlines()]

    def height(t):
        ys = [y + vy * t for _, y, _, vy in points]
        return max(ys) - min(ys)

    t = 0
    while height(t + 1) < height(t):
        t += 1
    lit = {(x + vx * t, y + vy * t) for x, y, vx, vy in points}
    xs, ys = zip(*lit)
    rows = ["".join("#" if (x, y) in lit else "." for x in range(min(xs), max(xs) + 1))
            for y in range(min(ys), max(ys) + 1)]
    return t, rows


def solve_part_1(input_data: str) -> str:
    return "\n" + "\n".join(_align(input_data)[1])


def solve_part_2(input_data: str) -> int:
    return _align(input_data)[0]
