import re


class _Group:
    def __init__(self, army, line):
        self.army = army
        self.units, self.hp, self.damage, self.initiative = map(int, re.findall(r"\d+", line))
        self.kind = re.search(r"(\w+) damage", line)[1]
        self.weak, self.immune = (
            set(m[1].split(", ")) if (m := re.search(rf"{word} to ([^;)]+)", line)) else set()
            for word in ("weak", "immune"))

    def power(self):
        return self.units * self.damage

    def damage_to(self, other):
        if self.kind in other.immune:
            return 0
        return self.power() * (2 if self.kind in other.weak else 1)


def _fight(input_data, boost=0):
    """Return (winning army or None on stalemate, units left)."""
    groups = []
    for army, section in enumerate(input_data.strip().split("\n\n")):
        groups += [_Group(army, line) for line in section.splitlines()[1:]]
    for group in groups:
        if group.army == 0:
            group.damage += boost

    while len({g.army for g in groups}) == 2:
        targets, chosen = {}, set()
        for group in sorted(groups, key=lambda g: (-g.power(), -g.initiative)):
            options = [o for o in groups if o.army != group.army and o not in chosen and group.damage_to(o)]
            if options:
                target = max(options, key=lambda o: (group.damage_to(o), o.power(), o.initiative))
                targets[group] = target
                chosen.add(target)

        killed = 0
        for group in sorted(targets, key=lambda g: -g.initiative):
            if group.units > 0:
                target = targets[group]
                losses = min(target.units, group.damage_to(target) // target.hp)
                target.units -= losses
                killed += losses
        if not killed:
            return None, 0
        groups = [g for g in groups if g.units > 0]
    return groups[0].army, sum(g.units for g in groups)


def solve_part_1(input_data: str) -> int:
    return _fight(input_data)[1]


def solve_part_2(input_data: str) -> int:
    # The outcome is not monotonic in the boost, so search linearly
    boost = 1
    while True:
        winner, units = _fight(input_data, boost)
        if winner == 0:
            return units
        boost += 1
