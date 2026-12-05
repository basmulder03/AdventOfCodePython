from typing import Any


def _press(value: int, button: str) -> int:
    if button == "oct":
        return int(f"{value:o}")
    if button == "bksp":
        return value // 10
    if "->" in button:
        old, new = button.split("->")
        return int(str(value).replace(old, new))
    if button[0] == "*":
        return value * int(button[1:])
    if button[0] == "/":
        return value // int(button[1:])
    return value * 10 + int(button)


def _reachable(input_data: str, presses: float, limit: float = float("inf")) -> set[int]:
    buttons = [token.strip("[]") for token in input_data.split()]
    seen = frontier = {0}
    while frontier and presses:
        frontier = {_press(v, b) for v in frontier for b in buttons} - seen
        frontier = {v for v in frontier if v <= limit}
        seen = seen | frontier
        presses -= 1
    return seen


def solve_part_1(input_data: str) -> Any:
    return sum(_reachable(input_data, presses=3))


def solve_part_2(input_data: str) -> Any:
    return sum(_reachable(input_data, presses=float("inf"), limit=9999))
