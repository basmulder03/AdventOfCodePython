import re


def _graph(input_data):
    edges = re.findall(r"Step (\w) must be finished before step (\w)", input_data)
    requires = {step: set() for edge in edges for step in edge}
    for before, after in edges:
        requires[after].add(before)
    return requires


def solve_part_1(input_data: str) -> str:
    requires = _graph(input_data)
    done = []
    while len(done) < len(requires):
        done.append(min(s for s, r in requires.items() if s not in done and r <= set(done)))
    return "".join(done)


def solve_part_2(input_data: str, workers: int = 5, base: int = 60) -> int:
    requires = _graph(input_data)
    done, running, time = set(), {}, 0
    while len(done) < len(requires):
        for step in sorted(requires):
            if len(running) < workers and step not in done and step not in running and requires[step] <= done:
                running[step] = time + base + ord(step) - ord("A") + 1
        time = min(running.values())
        for step in [s for s, end in running.items() if end == time]:
            done.add(step)
            del running[step]
    return time
