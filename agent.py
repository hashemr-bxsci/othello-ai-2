# Corner Compass Othello
# Team: Barack, Sha, Rehan, Aiden
# agent.py - the AI. Minimax with alpha-beta, it steers toward the corners

from board import WHITE

INF = 10 ** 9

W = [
    [100, -20, 10, 5, 5, 10, -20, 100],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [10, -2, -1, -1, -1, -1, -2, 10],
    [5, -2, -1, -1, -1, -1, -2, 5],
    [5, -2, -1, -1, -1, -1, -2, 5],
    [10, -2, -1, -1, -1, -1, -2, 10],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [100, -20, 10, 5, 5, 10, -20, 100],
]


class CornerCompass:
    def __init__(self, side=WHITE, depth=3):
        self.side = side
        self.depth = depth

    def value(self, board):
        me = self.side
        pos = 0
        mine = theirs = 0
        for r in range(8):
            row = board.grid[r]
            for c in range(8):
                v = row[c]
                if v == me:
                    pos += W[r][c]
                    mine += 1
                elif v:
                    pos -= W[r][c]
                    theirs += 1
        mob = len(board.moves(me)) - len(board.moves(-me))
        late = (mine + theirs) / 16.0
        return pos + 6 * mob + (1 + late) * (mine - theirs)

    def finish(self, board):
        return 1000 * (board.count(self.side) - board.count(-self.side))

    def search(self, board, side, depth, alpha, beta):
        opts = board.moves(side)
        if not opts:
            if not board.moves(-side):
                return self.finish(board)
            return self.search(board, -side, depth, alpha, beta)
        if depth == 0:
            return self.value(board)
        order = sorted(opts, key=lambda m: -W[m[0]][m[1]])
        if side == self.side:
            best = -INF
            for m in order:
                nb = board.copy()
                nb.place(m[0], m[1], side, opts[m])
                best = max(best, self.search(nb, -side, depth - 1, alpha, beta))
                alpha = max(alpha, best)
                if alpha >= beta:
                    break
            return best
        best = INF
        for m in order:
            nb = board.copy()
            nb.place(m[0], m[1], side, opts[m])
            best = min(best, self.search(nb, -side, depth - 1, alpha, beta))
            beta = min(beta, best)
            if alpha >= beta:
                break
        return best

    def pick(self, game):
        opts = game.options
        choice, top = None, -INF - 1
        for m in sorted(opts, key=lambda m: -W[m[0]][m[1]]):
            nb = game.board.copy()
            nb.place(m[0], m[1], self.side, opts[m])
            v = self.search(nb, -self.side, self.depth - 1, -INF, INF)
            if v > top:
                choice, top = m, v
        return choice
