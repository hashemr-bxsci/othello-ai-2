# Corner Compass Othello
# Team: Barack, Sha, Rehan, Aiden
# raycast.py - walks the eight directions out of a square

DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def ray(grid, r, c, dr, dc, side):
    caught = []
    r += dr
    c += dc
    while 0 <= r < 8 and 0 <= c < 8:
        v = grid[r][c]
        if v == 0:
            return []
        if v == side:
            return caught
        caught.append((r, c))
        r += dr
        c += dc
    return []


def flips(grid, r, c, side):
    if grid[r][c] != 0:
        return []
    out = []
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 8 and 0 <= nc < 8 and grid[nr][nc] == -side:
            out += ray(grid, r, c, dr, dc, side)
    return out
