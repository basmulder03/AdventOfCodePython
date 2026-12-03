import re
from collections import Counter


def _claims(input_data):
    return [tuple(map(int, re.findall(r"\d+", line))) for line in input_data.splitlines()]


def _cells(claim):
    _, x, y, w, h = claim
    return ((i, j) for i in range(x, x + w) for j in range(y, y + h))


def _coverage(claims):
    return Counter(cell for claim in claims for cell in _cells(claim))


def solve_part_1(input_data: str) -> int:
    return sum(n > 1 for n in _coverage(_claims(input_data)).values())


def solve_part_2(input_data: str) -> int:
    claims = _claims(input_data)
    coverage = _coverage(claims)
    return next(c[0] for c in claims if all(coverage[cell] == 1 for cell in _cells(c)))
