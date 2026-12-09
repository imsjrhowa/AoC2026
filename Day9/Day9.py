# AoC 2026 Day 9
#Challenge 1 = 
#Challenge 2 = 

import sys
import os

from dataclasses import dataclass, field
from typing import Any, List
import z3

@dataclass
class Node:
    value: Any
    l: Any
    r: Any
    t: Any
    b: Any    

#   t
# l + r
#   b


# F-7
# |#|
# L-J

#  ...#..
#  ......
#  F...F.
#  L..7..
#  ......
#  ...#..

grid = []

def get_value(x, y):
    if 0 <= y < len(grid) and 0 <= x < len(grid[y]):
        return grid[y][x]
    return None

def p1(f):
    ret = 0
    global grid
    grid = [list(line.strip()) for line in f]

    map_nodes = {}

    for x in range(len(grid)):
        for y in range(len(grid[0])):
            map_nodes[(x,y)] = Node(get_value(x,y),0,0,0,0)

            
                   

    print( get_value(3,0) )
    
    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
