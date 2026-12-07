import re
from functools import cache
from typing import Any

import numpy as np


def solve_part_1(input_data: str) -> Any:
    rules = {}
    for line in input_data.splitlines():
        name = line.split()[0]
        nums = re.findall(r"[+-]?\d+", line)
        refs = re.findall(r"\b[A-Z]+\b", line)[1:]
        if " is at " in line:
            rules[name] = ("at", int(nums[0]), int(nums[1]))
        elif " from " in line:
            rules[name] = ("from", int(nums[0]), int(nums[1]), refs[0])
        else:
            rules[name] = ("mid", refs[0], refs[1])

    @cache
    def pos(name):
        r = rules[name]
        if r[0] == "at":
            return r[1], r[2]
        if r[0] == "from":
            x, y = pos(r[3])
            return x + r[1], y + r[2]
        (ax, ay), (bx, by) = pos(r[1]), pos(r[2])
        return (ax + bx) / 2, (ay + by) / 2

    x, y = pos("SHOVEL")
    return f"{int(x)},{int(y)}"


def solve_part_2(input_data: str) -> Any:
    rows = []
    for line in input_data.splitlines():
        nums = [int(n) for n in re.findall(r"[+-]?\d+", line)]
        names = re.findall(r"\b[A-Z]+\b", line)
        if " is at " in line:
            rows.append(({names[0]: 1}, nums))
        elif " from " in line:
            rows.append(({names[0]: 1, names[1]: -1}, nums))
        else:
            rows.append(({names[0]: 2, names[1]: -1, names[2]: -1}, [0, 0]))

    col = {n: i for i, n in enumerate(sorted({n for c, _ in rows for n in c}))}
    a = np.zeros((len(rows), len(col)))
    b = np.zeros((len(rows), 2))
    for i, (coeffs, rhs) in enumerate(rows):
        for n, f in coeffs.items():
            a[i, col[n]] += f
        b[i] = rhs

    x, y = np.linalg.lstsq(a, b, rcond=None)[0][col["X"]]
    return f"{round(x)},{round(y)}"
