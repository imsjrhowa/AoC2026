# AoC 2026 Day 10
#Challenge 1 = 40848261120
#Challenge 2 = 

import sys
import os
import math
from collections import deque

def read_grids(f):
    
    content = f.read()

    # Split the file into 3 grids using blank lines
    sections = content.strip().split("\n\n")

    grids = []

    for section in sections:
        # Each row becomes a list of characters
        grid = [list(line.strip()) for line in section.splitlines()]
        grids.append(grid)

    return grids

def p1(f):
    ret = 0

    content = f.read()
    # Split the file into 3 grids using blank lines
    sections = content.strip().split("\n\n")
    grids = []
    rows = []
    cols = []
    for section in sections:
        # Each row becomes a list of characters
        g = [list(line.strip()) for line in section.splitlines()]
        rows.append(len(g))
        cols.append(len(g[0]))
        grids.append(g)

#    grid = [list(line.strip()) for line in f]

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    idx = 0
    totals = []

    for grid in grids:

        BOTS = []
        GOALS = []

        for r in range(rows[idx]):
            for c in range(cols[idx]):
                if grid[r][c] == '@':
                    BOTS.append((r,c))
                elif grid[r][c] == 'S':
                    GOALS.append((r,c))

        print(BOTS)

        dist = 0
        for bot in BOTS:

            queue = deque([(bot, [])])
            visited = {bot}
            while queue:
                (r, c), path = queue.popleft()
                
                # Destination found
                if grid[r][c] == 'S':                                
                    dist += len(path)
                    break

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    # Check boundaries and walls
                    if (0 <= nr < rows[idx] and 0 <= nc < cols[idx] and grid[nr][nc] != '#' and (nr, nc) not in visited):
                        visited.add((nr, nc))
                        queue.append(((nr, nc), path + [(nr, nc)]))

            print(dist)

        totals.append(dist)
        idx+=1

        ret = math.prod(totals)
    
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))

def p2(f):
    ret = 0
    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
