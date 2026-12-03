from collections import Counter


def solve_part_1(input_data: str) -> int:
    counts = [set(Counter(box).values()) for box in input_data.split()]
    return sum(2 in c for c in counts) * sum(3 in c for c in counts)


def solve_part_2(input_data: str) -> str:
    seen = set()
    for box in input_data.split():
        for i in range(len(box)):
            key = (i, box[:i] + box[i + 1:])
            if key in seen:
                return key[1]
            seen.add(key)
