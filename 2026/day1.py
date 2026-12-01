from collections import defaultdict
from math import prod
from typing import Any


def solve_part_1(input_data: str) -> Any:
    lines = input_data.split("\n")
    count_dict = {}

    for line in lines:
        key = int(line)
        if key not in count_dict:
            count_dict[key] = 0
        count_dict[key] = count_dict[key] + 1

    ordered = sorted(count_dict.items(), key=lambda item: item[1], reverse=True)
    sol_list = [i[0] for i in ordered[0:3]]
    return prod(sol_list)


def solve_part_2(input_data: str) -> Any:
    lines = input_data.split("\n")
    count_dict = {}

    for line in lines:
        key = int(line)
        if key not in count_dict:
            count_dict[key] = 0
        count_dict[key] = count_dict[key] + 1

    ordered = sorted(count_dict.items(), key=lambda item: item[1], reverse=False)
    sol_list = [i[0] for i in ordered[0:3]]
    return prod(sol_list)
