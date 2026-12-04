from typing import Any


def _shortest_period(barcode: str) -> int:
    for period in range(1, len(barcode)):
        if all(len(set(barcode[i::period]) - {"?"}) <= 1 for i in range(period)):
            return period
    return len(barcode)


def solve_part_1(input_data: str) -> Any:
    return sum(_shortest_period(barcode) for barcode in input_data.split())


def solve_part_2(input_data: str) -> Any:
    return _shortest_period(input_data.replace("\n", ""))
