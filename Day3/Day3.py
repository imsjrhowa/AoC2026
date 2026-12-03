# AoC 2026 Day 3
#Challenge 1 = 303
#Challenge 2 = 1147

import sys
import os

all_rows = []
dw = 0
dh = 0

def check(x,y):
    global dw
    global dh
    if x < dw and y < dh:
        return all_rows[x][y]
    return ''

def p1(f):
    ret = 0

    global all_rows
    global dw
    global dh
    for line in f:
        dh += 1
        dw = len(line)
        all_rows.append(list(line.strip()))

    for ix in range(dw):
        for iy in range(dh):
            for s in range(dw):                
                if check(ix,iy) == '#' and check(ix,iy+s+1) == '#' and check(ix+s+1,iy) == '#' and check(ix+s+1,iy+s+1) == '#':
                    ret += 1
    
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0

    global all_rows
    global dw
    global dh

    # reset globals
    all_rows = []
    dw = 0
    dh = 0

    for line in f:
        dh += 1
        dw = len(line)
        all_rows.append(list(line.strip()))

    locs = []

    for ix in range(dw):
        for iy in range(dh):
            if check(ix,iy) == '#':
                locs.append((ix,iy))

    squares = set()

    for x1, y1 in locs:
        for x2, y2 in locs:
            if (x1, y1) == (x2, y2):
                continue

            dx = x2 - x1
            dy = y2 - y1

            # Rotate the diagonal vector 90 degrees
            # if we find # at the rotation locations then we have a sqr.
            p3 = (x1 - dy, y1 + dx)
            p4 = (x2 - dy, y2 + dx)

            if p3 in locs and p4 in locs:
                squares.add(frozenset({(x1, y1), (x2, y2), p3, p4}))

    ret = len(squares)            

    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
