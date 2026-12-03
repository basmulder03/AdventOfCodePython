import re
from collections import Counter, defaultdict


def _sleep_minutes(input_data):
    sleep = defaultdict(Counter)
    guard = start = None
    for line in sorted(input_data.splitlines()):
        minute = int(line[15:17])
        if match := re.search(r"#(\d+)", line):
            guard = int(match[1])
        elif "falls" in line:
            start = minute
        else:
            sleep[guard].update(range(start, minute))
    return sleep


def solve_part_1(input_data: str) -> int:
    sleep = _sleep_minutes(input_data)
    guard = max(sleep, key=lambda g: sleep[g].total())
    return guard * sleep[guard].most_common(1)[0][0]


def solve_part_2(input_data: str) -> int:
    sleep = _sleep_minutes(input_data)
    _, guard, minute = max((n, g, m) for g, c in sleep.items() for m, n in c.items())
    return guard * minute
