_MOVES = {"N": -1j, "S": 1j, "W": -1, "E": 1}


def _distances(input_data):
    distances = {0: 0}
    positions = [0]
    pos = 0
    for char in input_data.strip()[1:-1]:
        if char == "(":
            positions.append(pos)
        elif char == "|":
            pos = positions[-1]
        elif char == ")":
            pos = positions.pop()
        else:
            following = pos + _MOVES[char]
            distances[following] = min(distances.get(following, float("inf")), distances[pos] + 1)
            pos = following
    return distances.values()


def solve_part_1(input_data: str) -> int:
    return max(_distances(input_data))


def solve_part_2(input_data: str) -> int:
    return sum(d >= 1000 for d in _distances(input_data))
