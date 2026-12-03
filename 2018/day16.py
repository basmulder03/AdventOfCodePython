import re
from operator import add, and_, eq, gt, mul, or_

# name -> (operation, A is register, B is register)
OPS = {}
for _name, _fn in (("add", add), ("mul", mul), ("ban", and_), ("bor", or_)):
    OPS[_name + "r"] = (_fn, True, True)
    OPS[_name + "i"] = (_fn, True, False)
for _name, _fn in (("gt", gt), ("eq", eq)):
    OPS[_name + "ir"] = (_fn, False, True)
    OPS[_name + "ri"] = (_fn, True, False)
    OPS[_name + "rr"] = (_fn, True, True)
OPS["setr"] = (lambda a, b: a, True, False)
OPS["seti"] = (lambda a, b: a, False, False)


def execute(name, a, b, c, registers):
    fn, a_register, b_register = OPS[name]
    registers[c] = int(fn(registers[a] if a_register else a, registers[b] if b_register else b))


def _parse(input_data):
    samples_text, program_text = input_data.split("\n\n\n\n")
    numbers = [int(n) for n in re.findall(r"\d+", samples_text)]
    samples = [(numbers[i:i + 4], numbers[i + 4:i + 8], numbers[i + 8:i + 12])
               for i in range(0, len(numbers), 12)]
    program = [list(map(int, line.split())) for line in program_text.splitlines()]
    return samples, program


def _matches(before, instruction, after):
    matching = set()
    for name in OPS:
        registers = before.copy()
        execute(name, *instruction[1:], registers)
        if registers == after:
            matching.add(name)
    return matching


def solve_part_1(input_data: str) -> int:
    return sum(len(_matches(*sample)) >= 3 for sample in _parse(input_data)[0])


def solve_part_2(input_data: str) -> int:
    samples, program = _parse(input_data)
    candidates = {code: set(OPS) for code in range(16)}
    for before, instruction, after in samples:
        candidates[instruction[0]] &= _matches(before, instruction, after)
    opcodes = {}
    while len(opcodes) < 16:
        for code, names in candidates.items():
            remaining = names - set(opcodes.values())
            if len(remaining) == 1:
                opcodes[code] = remaining.pop()
    registers = [0, 0, 0, 0]
    for code, a, b, c in program:
        execute(opcodes[code], a, b, c, registers)
    return registers[0]
