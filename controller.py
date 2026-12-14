# Corner Compass Othello
# Team: Barack, Sha, Rehan, Aiden
# controller.py - mouse, keys, and when the AI gets to move

import pygame
from board import BLACK, WHITE

PAUSE = 450


class Controller:
    def __init__(self, game, view, bot):
        self.game = game
        self.view = view
        self.bot = bot
        self.human = BLACK
        self.wait_until = 0

    def restart(self):
        self.game.reset()
        self.wait_until = 0

    def handle(self, event):
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return False
            if event.key == pygame.K_r:
                self.restart()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            g = self.game
            if not g.over and g.turn == self.human:
                spot = self.view.cell_at(event.pos)
                if spot and g.play(*spot):
                    self.wait_until = pygame.time.get_ticks() + PAUSE
        return True

    def tick(self):
        g = self.game
        if g.over or g.turn != self.bot.side:
            return
        if pygame.time.get_ticks() < self.wait_until:
            return
        g.play(*self.bot.pick(g))
        self.wait_until = pygame.time.get_ticks() + PAUSE

    def status(self):
        g = self.game
        b, w = g.score()
        head = "Corner Compass  |  Black %d - White %d  |  " % (b, w)
        if g.over:
            win = g.winner()
            who = "Draw" if win == 0 else ("Black wins" if win == BLACK else "White wins")
            return head + who + ", press R to play again"
        if g.passed:
            who = "Black" if g.passed == BLACK else "White"
            return head + who + " has no move and passes"
        return head + ("Your move" if g.turn == self.human else "Computer is thinking")
