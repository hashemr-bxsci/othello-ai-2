# Corner Compass Othello
# Team: Barack, Sha, Rehan, Aiden
# view.py - draws the board

import pygame
from board import BLACK, WHITE

CELL = 70
MARGIN = 70
SIZE = CELL * 8 + MARGIN * 2

BG = (128, 128, 128)
GREEN = (34, 125, 58)
LINE = (0, 0, 0)
INK = (18, 18, 18)
PAPER = (245, 245, 245)
MARK = (200, 40, 40)


class View:
    def __init__(self):
        self.screen = pygame.display.set_mode((SIZE, SIZE))
        self.caption = ""

    def cell_at(self, pos):
        x, y = pos[0] - MARGIN, pos[1] - MARGIN
        if x < 0 or y < 0:
            return None
        c, r = x // CELL, y // CELL
        if r > 7 or c > 7:
            return None
        return int(r), int(c)

    def center(self, r, c):
        return MARGIN + c * CELL + CELL // 2, MARGIN + r * CELL + CELL // 2

    def draw(self, game, hints=True):
        s = self.screen
        s.fill(BG)
        pygame.draw.rect(s, GREEN, (MARGIN, MARGIN, CELL * 8, CELL * 8))
        for i in range(9):
            a = MARGIN + i * CELL
            pygame.draw.line(s, LINE, (a, MARGIN), (a, MARGIN + CELL * 8), 1)
            pygame.draw.line(s, LINE, (MARGIN, a), (MARGIN + CELL * 8, a), 1)
        grid = game.board.grid
        for r in range(8):
            for c in range(8):
                v = grid[r][c]
                if v == BLACK:
                    pygame.draw.circle(s, INK, self.center(r, c), 29)
                elif v == WHITE:
                    pygame.draw.circle(s, PAPER, self.center(r, c), 29)
                    pygame.draw.circle(s, INK, self.center(r, c), 29, 1)
        if hints and not game.over and game.turn == BLACK:
            for r, c in game.options:
                pygame.draw.circle(s, INK, self.center(r, c), 11, 2)
        if game.last:
            pygame.draw.circle(s, MARK, self.center(*game.last), 4)

    def title(self, text):
        if text != self.caption:
            self.caption = text
            pygame.display.set_caption(text)
