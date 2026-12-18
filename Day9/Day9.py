# AoC 2026 Day 9
#Challenge 1 = 8151236441
#Challenge 2 = 

import sys
import os

# ┌
# ┘
# └
# ┐
# │
# ─
# .

# '|', (char)0xB3
# '-', (char)0xC4
# 'F', (char)0xDA
# '7', (char)0xBF
# 'L', (char)0xC0
# 'J', (char)0xD9

DIRS = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}

OPPOSITE = {
    "U": "D", 
    "D": "U", 
    "L": "R", 
    "R": "L"
}

SHAPES = {
    frozenset(["U", "D"]): "|",
    frozenset(["L", "R"]): "-",
    frozenset(["U", "R"]): "L", #bl
    frozenset(["U", "L"]): "J", #br
    frozenset(["D", "L"]): "7", #tr
    frozenset(["D", "R"]): "F", #tl
}

CHAR_TO_DIRS = {v: k for k, v in SHAPES.items()}

BASE_TIME = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def p1(f):
    ret = 0
    grid = [list(line.strip()) for line in f]
    
    rows = len(grid)
    cols = len(grid[0])

    changed = True
    while changed:
        changed = False
        for r in range(rows):
            for c in range(cols):

                # skip non open
                if grid[r][c] != ".":
                    continue

                forced = set()
                possible = set()

                for d, (dr, dc) in DIRS.items():
                    nr = r + dr
                    nc = c + dc

                    # is this point even on the grid
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                    
                    neighbor = grid[nr][nc]

                    if neighbor == ".":
                        possible.add(d)
                    elif neighbor in CHAR_TO_DIRS:
                        if OPPOSITE[d] in CHAR_TO_DIRS[neighbor]:
                            possible.add(d)
                            forced.add(d)

                if len(forced) == 2:
                    grid[r][c] = SHAPES[frozenset(forced)]
                    changed = True
                elif len(possible) == 2:
                    grid[r][c] = SHAPES[frozenset(possible)]
                    changed = True


    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch in BASE_TIME:
                ret += BASE_TIME[ch] * (1 + r + 1000 * c)

    # print the grid.
    for r in range(rows):
        for c in range(cols):
            print(grid[r][c],end="")
        print("",end="\n")

    
    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
