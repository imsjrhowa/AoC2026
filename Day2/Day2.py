# AoC 2026 Day 2
#Challenge 1 = 3769
#Challenge 2 = 6175

import sys
import os

currWayPoint = 0
def nextWaypoint( w, curr, locationToFind ):
    global currWayPoint
    dist = 0
    for i in range(len(w)):
        dist += 1
        currWayPoint += 1
        if currWayPoint >= len(w):
            currWayPoint = 0

        if w[currWayPoint] == locationToFind:
            return dist

    return 0

def step(w,p,index):
    return nextWaypoint(w,index,p[index])

def run(w,p):
    dist = 0

    for index in range(len(p)):
        dist += step(w, p, index)

    return dist

def p1(f):
    ret = 0

    program = ""
    waypoints = ['r','o','y','g','b','v']
 
    for line in f:
        program = line

    ret = run(waypoints, program)
    
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0

    program = ""
    waypoints = ['r','o','y','g','b','v']
    order = "rvbgyo"    
 
    for line in f:        
        program = ''.join(sorted(line, key=order.index))

    ret = run(waypoints, program)
    
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))