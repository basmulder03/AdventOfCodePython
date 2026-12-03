def _react(units):
    stack = []
    for unit in units:
        if stack and stack[-1] == unit.swapcase():
            stack.pop()
        else:
            stack.append(unit)
    return len(stack)


def solve_part_1(input_data: str) -> int:
    return _react(input_data.strip())


def solve_part_2(input_data: str) -> int:
    polymer = input_data.strip()
    return min(_react(c for c in polymer if c.lower() != t) for t in set(polymer.lower()))
