import re
from collections import deque


def _play(players, last):
    scores = [0] * players
    circle = deque([0])
    for marble in range(1, last + 1):
        if marble % 23:
            circle.rotate(-1)
            circle.append(marble)
        else:
            circle.rotate(7)
            scores[marble % players] += marble + circle.pop()
            circle.rotate(-1)
    return max(scores)


def solve_part_1(input_data: str) -> int:
    return _play(*map(int, re.findall(r"\d+", input_data)))


def solve_part_2(input_data: str) -> int:
    players, last = map(int, re.findall(r"\d+", input_data))
    return _play(players, last * 100)
