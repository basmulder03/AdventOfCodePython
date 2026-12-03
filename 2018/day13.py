_CARTS = {"^": -1j, "v": 1j, "<": -1, ">": 1}


def _simulate(input_data):
    """Yield each crash position, then the position of the last cart standing."""
    track, carts = {}, {}
    for y, line in enumerate(input_data.split("\n")):
        for x, char in enumerate(line):
            pos = complex(x, y)
            track[pos] = char
            if char in _CARTS:
                carts[pos] = (_CARTS[char], 0)
                track[pos] = "|" if char in "^v" else "-"

    while len(carts) > 1:
        for pos in sorted(carts, key=lambda p: (p.imag, p.real)):
            if pos not in carts:
                continue
            direction, turns = carts.pop(pos)
            pos += direction
            if pos in carts:
                del carts[pos]
                yield pos
                continue
            char = track[pos]
            if char == "+":
                # left, straight, right (y grows downwards)
                direction *= (-1j, 1, 1j)[turns % 3]
                turns += 1
            elif char == "/":
                direction = complex(-direction.imag, -direction.real)
            elif char == "\\":
                direction = complex(direction.imag, direction.real)
            carts[pos] = (direction, turns)
    yield from carts


def _format(pos):
    return f"{int(pos.real)},{int(pos.imag)}"


def solve_part_1(input_data: str) -> str:
    return _format(next(_simulate(input_data)))


def solve_part_2(input_data: str) -> str:
    *_, last = _simulate(input_data)
    return _format(last)
