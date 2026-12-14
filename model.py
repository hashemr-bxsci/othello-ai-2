# Corner Compass Othello
# Team: Barack, Sha, Rehan, Aiden
# model.py - whose turn it is, passes, and when the game ends

from board import Board, BLACK, WHITE


class Game:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = Board()
        self.turn = BLACK
        self.last = None
        self.over = False
        self.passed = None
        self.options = self.board.moves(self.turn)

    def play(self, r, c):
        if self.over or (r, c) not in self.options:
            return False
        self.board.place(r, c, self.turn, self.options[(r, c)])
        self.last = (r, c)
        self.advance()
        return True

    def advance(self):
        self.passed = None
        other = -self.turn
        nxt = self.board.moves(other)
        if nxt:
            self.turn = other
            self.options = nxt
            return
        mine = self.board.moves(self.turn)
        if mine:
            self.passed = other
            self.options = mine
            return
        self.over = True
        self.options = {}

    def score(self):
        return self.board.count(BLACK), self.board.count(WHITE)

    def winner(self):
        b, w = self.score()
        if b == w:
            return 0
        return BLACK if b > w else WHITE
