# Board functions
def create_board():
    return [
        [None, None, None],
        [None, None, None],
        [None, None, None]
    ]

def make_move(board, row, col, player):
    if board[row][col] is None:
        board[row][col] = player
        return True

    return False

def available_moves(board):
    moves = []

    for row in range(3):
        for col in range(3):
            if board[row][col] is None:
                moves.append((row, col))

    return moves

def is_full(board):
    return all(
        board[row][col] is not None
        for row in range(3)
        for col in range(3)
    )