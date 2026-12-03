def _node(numbers):
    """Return (metadata sum, value) of the next node."""
    n_children, n_meta = next(numbers), next(numbers)
    children = [_node(numbers) for _ in range(n_children)]
    meta = [next(numbers) for _ in range(n_meta)]
    total = sum(meta) + sum(c[0] for c in children)
    if not children:
        return total, sum(meta)
    return total, sum(children[m - 1][1] for m in meta if 0 < m <= len(children))


def solve_part_1(input_data: str) -> int:
    return _node(map(int, input_data.split()))[0]


def solve_part_2(input_data: str) -> int:
    return _node(map(int, input_data.split()))[1]
