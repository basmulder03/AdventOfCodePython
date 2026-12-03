from itertools import accumulate, cycle


def solve_part_1(input_data: str) -> int:
    return sum(map(int, input_data.split()))


def solve_part_2(input_data: str) -> int:
    seen = {0}
    for f in accumulate(cycle(map(int, input_data.split()))):
        if f in seen:
            return f
        seen.add(f)
