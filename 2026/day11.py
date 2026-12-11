import operator
import re
from math import inf
from typing import Any


_INSTRUCTION = re.compile(
    r"acc = (?:acc \+ (?P<add>-?\d+)|(?P<subtract_from>-?\d+) - acc)"
    r"(?: if acc (?P<comparison>[<>]) (?P<limit>-?\d+))?"
)
_COMPARISONS = {"<": operator.lt, ">": operator.gt}


def _parse_line(line: str):
    match = _INSTRUCTION.fullmatch(line.strip())
    if not match:
        raise ValueError(f"Unknown instruction: {line!r}")

    if match["add"] is not None:
        sign, x = 1, int(match["add"])
    else:
        sign, x = -1, int(match["subtract_from"])

    condition = None
    if match["comparison"]:
        condition = (_COMPARISONS[match["comparison"]], int(match["limit"]))
    return sign, x, condition


def solve_part_1(input_data: str) -> Any:
    acc = 2026
    for line in input_data.strip().splitlines():
        sign, x, condition = _parse_line(line)
        if condition:
            compare, limit = condition
            if not compare(acc, limit):
                continue
        acc = sign * acc + x
    return acc


def _merge(ranges: list[tuple]) -> list[tuple]:
    merged = []
    for low, high in sorted(ranges):
        if merged and low <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], high))
        else:
            merged.append((low, high))
    return merged


def _clip(ranges: list[tuple], low, high) -> list[tuple]:
    return [(max(a, low), min(b, high)) for a, b in ranges if a <= high and b >= low]


def _step_back(after: list[tuple], sign: int, x: int, condition) -> list[tuple]:
    if sign == 1:
        undone = [(low - x, high - x) for low, high in after]
    else:
        undone = [(x - high, x - low) for low, high in after]

    if not condition:
        return _merge(undone)

    compare, limit = condition
    below, above = (-inf, limit - 1), (limit + 1, inf)
    if compare is operator.lt:
        runs, skips = below, (limit, inf)
    else:
        runs, skips = above, (-inf, limit)

    return _merge(_clip(undone, *runs) + _clip(after, *skips))


def solve_part_2(input_data: str) -> Any:
    ranges = [(2026, 2026)]
    for line in reversed(input_data.strip().splitlines()):
        ranges = _step_back(ranges, *_parse_line(line))
    return sum(high - low + 1 for low, high in ranges)
