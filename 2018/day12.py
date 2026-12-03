def _parse(input_data):
    lines = input_data.split("\n")
    plants = {i for i, c in enumerate(lines[0].split(": ")[1]) if c == "#"}
    rules = {line[:5] for line in lines[1:] if line.endswith("=> #")}
    return plants, rules


def _grow(plants, rules):
    return {i for i in range(min(plants) - 2, max(plants) + 3)
            if "".join("#" if i + d in plants else "." for d in range(-2, 3)) in rules}


def solve_part_1(input_data: str) -> int:
    plants, rules = _parse(input_data)
    for _ in range(20):
        plants = _grow(plants, rules)
    return sum(plants)


def solve_part_2(input_data: str, generations: int = 50_000_000_000) -> int:
    plants, rules = _parse(input_data)
    for generation in range(1, generations + 1):
        grown = _grow(plants, rules)
        shift = min(grown) - min(plants)
        # Once the shape only glides, every remaining generation shifts it equally
        if grown == {p + shift for p in plants}:
            return sum(grown) + (generations - generation) * shift * len(grown)
        plants = grown
    return sum(plants)
