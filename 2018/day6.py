def _points(input_data):
    return [tuple(map(int, line.split(","))) for line in input_data.splitlines()]


def _bounds(points):
    xs, ys = zip(*points)
    return range(min(xs), max(xs) + 1), range(min(ys), max(ys) + 1)


def solve_part_1(input_data: str) -> int:
    points = _points(input_data)
    xs, ys = _bounds(points)
    area = [0] * len(points)
    infinite = set()
    for x in xs:
        for y in ys:
            distances = [abs(x - a) + abs(y - b) for a, b in points]
            best = min(distances)
            if distances.count(best) == 1:
                i = distances.index(best)
                area[i] += 1
                if x in (xs[0], xs[-1]) or y in (ys[0], ys[-1]):
                    infinite.add(i)
    return max(n for i, n in enumerate(area) if i not in infinite)


def solve_part_2(input_data: str, limit: int = 10000) -> int:
    points = _points(input_data)
    xs, ys = _bounds(points)
    margin = limit // len(points)
    x_sums = [sum(abs(x - a) for a, _ in points) for x in range(xs[0] - margin, xs[-1] + margin + 1)]
    y_sums = [sum(abs(y - b) for _, b in points) for y in range(ys[0] - margin, ys[-1] + margin + 1)]
    return sum(x + y < limit for x in x_sums for y in y_sums)
