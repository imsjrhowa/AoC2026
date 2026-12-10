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
    x: Any
    y: Any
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
map_nodes = {}

def get_value(x, y):
    if 0 <= y < len(grid) and 0 <= x < len(grid[y]):
        return grid[y][x]
    return None

def get_node(x,y) -> Node:  
    if (x,y) not in map_nodes:
        return None
    return map_nodes[(x,y)]

def process_node(n:Node):
    global map_nodes

    x = n.x
    y = n.y

    if n.value == '#':
        return
    
    # F
    if get_node(x-1,y) == None and get_node(x,y-1) == None:
        n.value = 'F'
    elif (get_node(x-1,y) == None or get_node(x-1,y).r == 0) and (get_node(x,y-1) == None or get_node(x,y-1).b == 0):
        n.value = 'F'

    # 7
    if get_node(x+1,y) == None and get_node(x,y-1) == None:
        n.value = '7'    
    elif (get_node(x+1,y) == None or get_node(x+1,y).l == 0) and (get_node(x,y-1) == None or get_node(x,y-1).b == 0):
        n.value = '7'
    

    # J
    if get_node(x+1,y) == None and get_node(x,y+1) == None:
        n.value = 'J'
    elif (get_node(x+1,y) == None or get_node(x+1,y).l == 0) and (get_node(x,y+1) == None or get_node(x,y+1).t == 0):
        n.value = 'J'

    # L
    if get_node(x-1,y) == None and get_node(x,y+1) == None:
        n.value = 'L'
    elif (get_node(x-1,y) == None or get_node(x-1,y).r == 0) and (get_node(x,y+1) == None or get_node(x,y+1).t == 0):
        n.value = 'L'

    if x == 1 and y == 0:
        print("")


    if get_node(x,y).value == '.':
        # -
        if (get_node(x-1,y) != None and get_node(x-1,y).r == 1 and get_node(x-1,y).value != '.' ) and (get_node(x+1,y) != None and get_node(x+1,y).l == 1 and get_node(x+1,y).value != '.'):
            n.value = '-'

        # |
        if (get_node(x,y-1) != None and get_node(x,y-1).b == 1 and get_node(x,y-1).value != '.' ) and (get_node(x,y+1) != None and get_node(x,y+1).t == 1 and get_node(x,y+1).value != '.'):
            n.value = '|'

    

def config_node(n):
    global map_nodes

    if n.value == 'F':
        n.b = 1
        n.r = 1
    elif n.value == '7':
        n.b = 1
        n.l = 1
    elif n.value == 'J':
        n.t = 1
        n.l = 1
    elif n.value == 'L':
        n.t = 1
        n.r = 1
    elif n.value == '|':
        n.t = 1
        n.b = 1
    elif n.value == '-':
        n.l = 1
        n.r = 1
    elif n.value == '.':
        n.t = 1
        n.r = 1
        n.b = 1
        n.l = 1

    map_nodes[(n.x,n.y)] = n

def p1(f):
    ret = 0
    global grid
    global map_nodes

    grid = [list(line.strip()) for line in f]

    map_nodes = {}

    for x in range(len(grid)):
        for y in range(len(grid[0])):
            map_nodes[(x,y)] = Node(get_value(x,y),x,y,0,0,0,0)

    print(get_node(0,0))

    for n in map_nodes:
        config_node(map_nodes[n])

    for n in map_nodes:
        process_node(map_nodes[n])        
        config_node(map_nodes[n])

    for n in map_nodes:
        process_node(map_nodes[n])        
        config_node(map_nodes[n])


    for n in map_nodes:
        config_node(map_nodes[n])


    print(get_node(0,0))



    for x in range(len(grid)):
        for y in range(len(grid[0])):
            print(map_nodes[(y,x)].value, end=" ")

        print("", end="\n")



    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
