# Main file
import pygame

from config import WIDTH, HEIGHT, FPS, BOARD_X, BOARD_Y, CELL_SIZE
from game.board import create_board, make_move
from game.rules import check_winner, check_draw
from game.render import draw_screen
from ai.minimax import best_move

# Setup
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("XO - Tic Tac Toe AI")
clock = pygame.time.Clock()

# Variables
board = create_board()
current_player = "X"
winner = None
draw = False
ai_mode = True
running = True

def restart_game():
    global board, current_player, winner, draw

    board = create_board()
    current_player = "X"
    winner = None
    draw = False

def change_mode():
    global ai_mode

    ai_mode = not ai_mode
    restart_game()

# Game loop
while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Keyboard
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()
            if event.key == pygame.K_m:
                change_mode()

        # Mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and winner is None and not draw:

                if ai_mode and current_player == "O":
                    continue

                mouse_x, mouse_y = event.pos
                col = (mouse_x - BOARD_X) // CELL_SIZE
                row = (mouse_y - BOARD_Y) // CELL_SIZE

                if 0 <= row < 3 and 0 <= col < 3:
                    if make_move(board, row, col, current_player):
                        winner = check_winner(board)
                        draw = check_draw(board)

                        if winner is None and not draw:

                            # AI turn
                            if ai_mode:
                                current_player = "O"
                                move = best_move(board)

                                if move is not None:
                                    ai_row, ai_col = move
                                    make_move(board, ai_row, ai_col, "O")

                                winner = check_winner(board)
                                draw = check_draw(board)
                                current_player = "X"

                            # Two players
                            else:
                                current_player = "O" if current_player == "X" else "X"

    draw_screen(screen, board, current_player, winner, draw, ai_mode)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()