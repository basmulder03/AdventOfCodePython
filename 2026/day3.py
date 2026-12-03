from typing import Any


def solve_part_1(input_data: str) -> Any:
    rows = [int(line.replace("#", "1").replace(".", "0"), 2) for line in input_data.split()]
    total = 0
    for y, top in enumerate(rows):
        for d, bottom in enumerate(rows[y + 1:], 1):
            both = top & bottom
            total += (both & (both >> d)).bit_count()
    return total


def solve_part_2(input_data: str) -> Any:
    rows = [int(line.replace("#", "1").replace(".", "0"), 2) for line in input_data.split()]
    total = 0
    for dx in range(1, len(rows)):
        for dy in range(len(rows) - dx):
            shift = dx - dy
            for y in range(len(rows) - dx - dy):
                far = rows[y + dx + dy]
                far = far >> shift if shift >= 0 else far << -shift
                corners = rows[y] & (rows[y + dy] >> dx) & (rows[y + dx] << dy) & far
                total += corners.bit_count()
    return total
