def _halting_values(input_data):
    """Yield the values the program compares register 0 against, until they repeat."""
    lines = input_data.splitlines()[1:]
    # The only two input specific constants of the hash
    seed, multiplier = int(lines[7].split()[1]), int(lines[11].split()[2])
    seen = set()
    value = 0
    while True:
        block = value | 0x10000
        value = seed
        while block:
            value = ((value + (block & 0xFF)) * multiplier) & 0xFFFFFF
            block >>= 8
        if value in seen:
            return
        seen.add(value)
        yield value


def solve_part_1(input_data: str) -> int:
    return next(_halting_values(input_data))


def solve_part_2(input_data: str) -> int:
    *_, last = _halting_values(input_data)
    return last
