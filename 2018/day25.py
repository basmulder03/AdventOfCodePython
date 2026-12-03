def solve_part_1(input_data: str) -> int:
    unvisited = {tuple(map(int, line.split(","))) for line in input_data.split()}
    constellations = 0
    while unvisited:
        constellations += 1
        stack = [unvisited.pop()]
        while stack:
            point = stack.pop()
            near = {o for o in unvisited if sum(abs(a - b) for a, b in zip(point, o)) <= 3}
            unvisited -= near
            stack.extend(near)
    return constellations


# Note: Day 25 is the last day and traditionally only has one part
# You get the second star for free after completing all other days!
