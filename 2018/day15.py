def _neighbours(pos, width):
    # reading order: up, left, right, down
    return pos - width, pos - 1, pos + 1, pos + width


def _step(start, in_range, open_cells, width):
    """Return the first step towards the nearest in-range cell, or None."""
    first = {n: n for n in _neighbours(start, width) if n in open_cells}
    frontier = list(first)
    seen = set(frontier) | {start}
    while frontier:
        reached = [p for p in frontier if p in in_range]
        if reached:
            return first[min(reached)]
        following = []
        for pos in frontier:
            for n in _neighbours(pos, width):
                if n in open_cells and n not in seen:
                    seen.add(n)
                    first[n] = first[pos]
                    following.append(n)
                elif n in following:
                    first[n] = min(first[n], first[pos])
        frontier = following
    return None


def _fight(input_data, elf_power=3, elves_must_survive=False):
    lines = input_data.split()
    width = len(lines[0])
    cells = "".join(lines)
    open_cells = {i for i, c in enumerate(cells) if c != "#"}
    units = {i: [c, 200] for i, c in enumerate(cells) if c in "EG"}
    open_cells -= units.keys()
    rounds = 0
    while True:
        for pos, unit in sorted(units.items()):
            if unit[1] <= 0:
                continue
            kind = unit[0]
            targets = [p for p, u in units.items() if u[0] != kind]
            if not targets:
                return rounds * sum(u[1] for u in units.values())
            in_range = {n for t in targets for n in _neighbours(t, width)}
            if pos not in in_range:
                step = _step(pos, in_range & open_cells, open_cells, width)
                if step is None:
                    continue
                del units[pos]
                open_cells.add(pos)
                open_cells.remove(step)
                units[step] = unit
                pos = step
            adjacent = [(units[n][1], n) for n in _neighbours(pos, width)
                        if n in units and units[n][0] != kind]
            if adjacent:
                _, victim = min(adjacent)
                units[victim][1] -= elf_power if kind == "E" else 3
                if units[victim][1] <= 0:
                    if elves_must_survive and units[victim][0] == "E":
                        return None
                    del units[victim]
                    open_cells.add(victim)
        rounds += 1


def solve_part_1(input_data: str) -> int:
    return _fight(input_data)


def solve_part_2(input_data: str) -> int:
    power = 4
    while (outcome := _fight(input_data, power, elves_must_survive=True)) is None:
        power += 1
    return outcome
