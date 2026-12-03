def _recipes():
    """Yield the scoreboard, growing it forever."""
    board = bytearray((3, 7))
    a, b = 0, 1
    while True:
        total = board[a] + board[b]
        if total >= 10:
            board.append(1)
            yield board
        board.append(total % 10)
        yield board
        a = (a + 1 + board[a]) % len(board)
        b = (b + 1 + board[b]) % len(board)


def solve_part_1(input_data: str) -> str:
    n = int(input_data)
    for board in _recipes():
        if len(board) >= n + 10:
            return "".join(map(str, board[n:n + 10]))


def solve_part_2(input_data: str) -> int:
    target = bytearray(map(int, input_data.strip()))
    for board in _recipes():
        if board.endswith(target):
            return len(board) - len(target)
