# AI (Minimax)
from game.rules import check_winner
from game.board import available_moves

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    moves = available_moves(board)

    if not moves:
        return 0

    # Computer turn
    if is_maximizing:
        best_score = float("-inf")

        for row, col in moves:
            board[row][col] = "O"
            score = minimax(board, depth + 1, False)
            board[row][col] = None
            best_score = max(best_score, score)

        return best_score

    # Player turn
    best_score = float("inf")

    for row, col in moves:
        board[row][col] = "X"
        score = minimax(board, depth + 1, True)
        board[row][col] = None
        best_score = min(best_score, score)

    return best_score

def best_move(board):
    best_score = float("-inf")
    move = None

    for row, col in available_moves(board):
        board[row][col] = "O"
        score = minimax(board, 0, False)
        board[row][col] = None

        if score > best_score:
            best_score = score
            move = (row, col)

    return move