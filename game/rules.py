# Game rules
def check_winner(board):
    # Rows
    for row in range(3):
        if board[row][0] is not None and board[row][0] == board[row][1] == board[row][2]:
            return board[row][0]

    # Columns
    for col in range(3):
        if board[0][col] is not None and board[0][col] == board[1][col] == board[2][col]:
            return board[0][col]

    # Diagonals
    if board[0][0] is not None and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]

    if board[0][2] is not None and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    return None

def check_draw(board):
    return check_winner(board) is None and all(
        cell is not None
        for row in board
        for cell in row
    )