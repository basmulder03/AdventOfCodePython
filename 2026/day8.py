from math import isqrt
from typing import Any

def _parse(input_data: str):
    seed, start, length = (
        line.split(":")[1].strip() for line in input_data.strip().splitlines()
    )
    return seed, int(start), int(length)

def _char_at(seed, p):
    while p >= len(seed):
        d = p - len(seed)
        n = (isqrt(8 * d + 1) + 1) // 2
        p = 2 * n - 2 - (d - n * (n - 1) // 2)
    return seed[p]

def solve_part_1(input_data: str) -> Any:
    seed, start, length = _parse(input_data)
    return "".join(_char_at(seed, p) for p in range(start - 1, start - 1 + length))


def solve_part_2(input_data: str) -> Any:
    seed, start, length = _parse(input_data)
    start += 100_000_000_000_000
    return "".join(_char_at(seed, p) for p in range(start - 1, start - 1 + length))
