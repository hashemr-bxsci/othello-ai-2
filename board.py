# Corner Compass Othello
# Team: Barack, Sha, Rehan, Aiden
# board.py - the grid and the rules for placing discs

import raycast

EMPTY, BLACK, WHITE = 0, 1, -1
SIZE = 8


class Board:
    def __init__(self):
        self.grid = [[EMPTY] * SIZE for _ in range(SIZE)]
        self.grid[3][3] = self.grid[4][4] = WHITE
        self.grid[3][4] = self.grid[4][3] = BLACK

    def copy(self):
        b = Board.__new__(Board)
        b.grid = [row[:] for row in self.grid]
        return b

    def moves(self, side):
        found = {}
        for r in range(SIZE):
            row = self.grid[r]
            for c in range(SIZE):
                if row[c] == EMPTY:
                    f = raycast.flips(self.grid, r, c, side)
                    if f:
                        found[(r, c)] = f
        return found

    def place(self, r, c, side, flips=None):
        if flips is None:
            flips = raycast.flips(self.grid, r, c, side)
        if not flips:
            return False
        self.grid[r][c] = side
        for fr, fc in flips:
            self.grid[fr][fc] = side
        return True

    def count(self, side):
        return sum(row.count(side) for row in self.grid)
