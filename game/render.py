# Drawing
import pygame

from config import (
    WIDTH, BG, BOARD_COLOR,
    WHITE, BLUE, RED, GREEN, GRAY,
    BOARD_X, BOARD_Y, CELL_SIZE
)

def draw_screen(screen, board, current_player, winner, draw, ai_mode):
    screen.fill(BG)

    # Board
    pygame.draw.rect(
        screen,
        BOARD_COLOR,
        (BOARD_X, BOARD_Y, CELL_SIZE * 3, CELL_SIZE * 3),
        border_radius=12
    )

    # Grid lines
    for i in range(1, 3):
        x = BOARD_X + i * CELL_SIZE
        y = BOARD_Y + i * CELL_SIZE

        pygame.draw.line(screen, WHITE, (x, BOARD_Y), (x, BOARD_Y + CELL_SIZE * 3), 5)
        pygame.draw.line(screen, WHITE, (BOARD_X, y), (BOARD_X + CELL_SIZE * 3, y), 5)

    # X and O
    for row in range(3):
        for col in range(3):
            center_x = BOARD_X + col * CELL_SIZE + CELL_SIZE // 2
            center_y = BOARD_Y + row * CELL_SIZE + CELL_SIZE // 2
            cell = board[row][col]

            if cell == "X":
                offset = 45
                pygame.draw.line(
                    screen, RED,
                    (center_x - offset, center_y - offset),
                    (center_x + offset, center_y + offset),
                    12
                )
                pygame.draw.line(
                    screen, RED,
                    (center_x + offset, center_y - offset),
                    (center_x - offset, center_y + offset),
                    12
                )

            elif cell == "O":
                pygame.draw.circle(screen, BLUE, (center_x, center_y), 48, 12)

    # Fonts
    title_font = pygame.font.SysFont("arial", 32, bold=True)
    info_font = pygame.font.SysFont("arial", 24)
    small_font = pygame.font.SysFont("arial", 19)

    # Status message
    if winner:
        message = f"Player {winner} Wins!"
        color = GREEN
    elif draw:
        message = "Game Draw!"
        color = GRAY
    elif ai_mode and current_player == "X":
        message = "Your Turn (X)"
        color = RED
    elif ai_mode:
        message = "Computer Turn (O)"
        color = BLUE
    else:
        message = f"Player {current_player} Turn"
        color = RED if current_player == "X" else BLUE

    title = title_font.render(message, True, color)
    screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 590))

    # Mode
    mode_text = "Mode: VS Computer" if ai_mode else "Mode: Two Players"
    mode_surface = info_font.render(mode_text, True, WHITE)
    screen.blit(mode_surface, (WIDTH // 2 - mode_surface.get_width() // 2, 630))

    # Controls
    controls = small_font.render("R: Restart     M: Change Mode", True, GRAY)
    screen.blit(controls, (WIDTH // 2 - controls.get_width() // 2, 670))