import re


def _flow(input_data):
    """Return (settled water, flowing water) within the scanned rows."""
    clay = set()
    for line in input_data.splitlines():
        axis, a, b, c = line[0], *map(int, re.findall(r"\d+", line))
        for v in range(b, c + 1):
            clay.add((a, v) if axis == "x" else (v, a))
    top, bottom = min(y for _, y in clay), max(y for _, y in clay)

    settled, flowing = set(), set()
    sources = [(500, 0)]
    while sources:
        x, y = sources.pop()
        if (x, y) in settled:
            continue
        # Fall until hitting a floor, the end of the scan or an already traced stream
        while y < bottom and (x, y + 1) not in clay and (x, y + 1) not in settled and (x, y + 1) not in flowing:
            y += 1
            flowing.add((x, y))
        if y >= bottom or (x, y + 1) not in clay and (x, y + 1) not in settled:
            continue
        # Fill upwards layer by layer until the water can spill over an edge
        while True:
            row, spills = [x], []
            for step in (-1, 1):
                i = x
                while (i, y + 1) in clay or (i, y + 1) in settled:
                    if (i + step, y) in clay:
                        break
                    i += step
                    row.append(i)
                else:
                    spills.append((i, y))
            cells = {(i, y) for i in row}
            if spills:
                flowing |= cells
                sources.extend(spills)
                break
            settled |= cells
            y -= 1
    in_range = {p for p in flowing | settled if top <= p[1] <= bottom}
    return settled & in_range, in_range - settled


def solve_part_1(input_data: str) -> int:
    settled, flowing = _flow(input_data)
    return len(settled) + len(flowing)


def solve_part_2(input_data: str) -> int:
    return len(_flow(input_data)[0])
