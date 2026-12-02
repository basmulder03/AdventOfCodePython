from collections import Counter
from typing import Any

pattern = "roygbv"

def solve_part_1(input_data: str) -> Any:
    pos = total = 0
    for ch in input_data.strip():
        c = pattern.index(ch)
        total += (c - pos - 1) % 6 + 1
        pos = c
    return total



def solve_part_2(input_data: str) -> Any:
    left = Counter(pattern.index(ch) for ch in input_data.strip())
    pos = total = 0
    while +left:
        c = max((k for k in left if left[k]), key=lambda k: (k - pos - 1) % 6 + 1)
        left[c] -= 1
        total += (c - pos - 1) % 6 + 1
        pos = c
    return total
