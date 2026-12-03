from .day16 import execute


def _target(input_data, start):
    """Run the setup code and return the number the main loop factorises."""
    lines = input_data.splitlines()
    ip_register = int(lines[0].split()[1])
    program = [(op, int(a), int(b), int(c)) for op, a, b, c in map(str.split, lines[1:])]
    registers = [start, 0, 0, 0, 0, 0]
    ip = 0
    # The setup ends by jumping back to instruction 1
    while ip != 1:
        registers[ip_register] = ip
        execute(*program[ip], registers)
        ip = registers[ip_register] + 1
    return max(registers)


def _divisor_sum(n):
    # The device program adds up every divisor of n, in O(n^2)
    return sum({d for i in range(1, int(n ** 0.5) + 1) if n % i == 0 for d in (i, n // i)})


def solve_part_1(input_data: str) -> int:
    return _divisor_sum(_target(input_data, 0))


def solve_part_2(input_data: str) -> int:
    return _divisor_sum(_target(input_data, 1))
