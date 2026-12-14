# Corner Compass Othello
# Team: Barack, Sha, Rehan, Aiden
# main.py - starts the game. Black is you, White is the computer.
# R restarts, ESC quits.

import asyncio
import pygame

from agent import CornerCompass
from board import WHITE
from controller import Controller
from model import Game
from view import View


async def main():
    pygame.init()
    game = Game()
    view = View()
    ctl = Controller(game, view, CornerCompass(WHITE))
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if not ctl.handle(event):
                running = False
        ctl.tick()
        view.draw(game)
        view.title(ctl.status())
        pygame.display.flip()
        clock.tick(60)
        await asyncio.sleep(0)
    pygame.quit()


asyncio.run(main())
