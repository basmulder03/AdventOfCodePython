from collections import Counter
from heapq import nsmallest
from math import prod
from operator import itemgetter
from typing import Any


def solve_part_1(input_data: str) -> Any:
    counts = Counter(input_data.split())
    return prod(int(key) for key, _ in counts.most_common(3))


def solve_part_2(input_data: str) -> Any:
    counts = Counter(input_data.split())
    return prod(int(key) for key, _ in nsmallest(3, counts.items(), key=itemgetter(1)))
