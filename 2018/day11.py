def _summed_area(serial):
    table = [[0] * 301 for _ in range(301)]
    for y in range(1, 301):
        for x in range(1, 301):
            rack = x + 10
            power = (rack * y + serial) * rack // 100 % 10 - 5
            table[y][x] = power + table[y - 1][x] + table[y][x - 1] - table[y - 1][x - 1]
    return table


def _best(table, size):
    """Return (power, x, y) of the best square of the given size."""
    return max(
        (table[y + size][x + size] - table[y][x + size] - table[y + size][x] + table[y][x], x + 1, y + 1)
        for y in range(301 - size) for x in range(301 - size))


def solve_part_1(input_data: str) -> str:
    _, x, y = _best(_summed_area(int(input_data)), 3)
    return f"{x},{y}"


def solve_part_2(input_data: str) -> str:
    table = _summed_area(int(input_data))
    (_, x, y), size = max((_best(table, s), s) for s in range(1, 301))
    return f"{x},{y},{size}"
