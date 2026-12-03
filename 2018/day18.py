def _step(grid):
    size = len(grid)
    rows = []
    for y, row in enumerate(grid):
        new = []
        for x, acre in enumerate(row):
            around = "".join(r[max(x - 1, 0):x + 2] for r in grid[max(y - 1, 0):min(y + 2, size)])
            if acre == ".":
                new.append("|" if around.count("|") >= 3 else ".")
            elif acre == "|":
                new.append("#" if around.count("#") >= 3 else "|")
            else:
                # the count of lumberyards includes the acre itself
                new.append("#" if around.count("#") >= 2 and "|" in around else ".")
        rows.append("".join(new))
    return tuple(rows)


def _value_after(input_data, minutes):
    grid = tuple(input_data.split())
    history, seen = [grid], {grid: 0}
    for minute in range(1, minutes + 1):
        grid = _step(grid)
        if grid in seen:
            start = seen[grid]
            grid = history[start + (minutes - start) % (minute - start)]
            break
        seen[grid] = minute
        history.append(grid)
    area = "".join(grid)
    return area.count("|") * area.count("#")


def solve_part_1(input_data: str) -> int:
    return _value_after(input_data, 10)


def solve_part_2(input_data: str) -> int:
    return _value_after(input_data, 1_000_000_000)
