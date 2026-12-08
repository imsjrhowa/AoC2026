# AoC 2026 Day 7
#Challenge 1 = 16477,15111
#Challenge 2 = 15797,15050

import sys
import os
from collections import deque
from dataclasses import dataclass, field
from typing import Any, List
import z3

@dataclass
class Inst:
    value: Any
    action: Any
    x: Any
    y: Any
    frm: Any
    

def processInstruction(line):

    id = line.split(" ")[0]
    
    line = line.replace("is at", "@")
    line = line.replace("is between", ":")
    line = line.replace("is", "|")

    action = ""
    x = 0
    y = 0
    frm = ""
    if '@' in line:
        corrds = line.split(" @ ")[1].split(",")
        x = int(corrds[0])
        y = int(corrds[1])
        action = "set"
    elif ':' in line:
        action = "btw"
        corrds = line.split(" : ")[1].split(" and ")
        x = corrds[0]
        y = corrds[1]
    elif '|' in line:
        action = "add"
        corrds = line.split("|")[1].split(" from")[0].split(",")
        x = int(corrds[0])
        y = int(corrds[1])
        frm = line.split("from ")[1]

    return Inst(id,action,x,y,frm)

inst_dict = {}

def getValue(I, x, y):
    global inst_dict

    local = inst_dict[I]
    print(local)

    if inst_dict[I].action == "set":
        return (inst_dict[I].x, inst_dict[I].y )
    elif inst_dict[I].action == "add":
        (rx,ry) = getValue(inst_dict[I].frm,0,0)
        return ( rx + inst_dict[I].x , ry + inst_dict[I].y )
    elif inst_dict[I].action == "btw":
        (x1,y1) = getValue(inst_dict[I].x,0,0)
        (x2,y2) = getValue(inst_dict[I].y,0,0)
        return ((x1+x2)//2, (y1+y2)//2)

def p1(f):
    global inst_dict
    ret = 0

    instruction_array = []

    for line in f:
        instruction_array.append( processInstruction(line.strip()) )

    inst_dict = {inst.value: inst for inst in instruction_array}
    start = "SHOVEL"

    ret = getValue(start ,0,0)

    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))

coords = {}
def get_var(name):
    global coords
    if name not in coords:
      # Use z3.Real instead of z3.Int to avoid unsolvable midpoints
      # on disconnected, unused noise equations in the input.
      coords[name] = (z3.Real(f"{name}_x"), z3.Real(f"{name}_y"))
    return coords[name]

def p2(f):
  solver = z3.Solver()

  if True:
    for line in f:
        parts = line.strip().split()
        if not parts:
            continue

        target_x, target_y = get_var(parts[0])

        if parts[2] == "at":
            # Format: "A is at 123,456"
            x, y = map(int, parts[3].split(","))
            solver.add(target_x == x)
            solver.add(target_y == y)

        elif parts[2] == "between":
            # Format: "A is between B and C"
            b_x, b_y = get_var(parts[3])
            c_x, c_y = get_var(parts[5])
            solver.add(2 * target_x == b_x + c_x)
            solver.add(2 * target_y == b_y + c_y)

        else:
            # Format: "A is +12,-34 from B"
            dx, dy = map(int, parts[2].split(","))
            b_x, b_y = get_var(parts[4])
            solver.add(target_x == b_x + dx)
            solver.add(target_y == b_y + dy)

    if solver.check() == z3.sat:
        model = solver.model()
        x_coord, y_coord = get_var("X")
        ret = model[x_coord],model[y_coord]
    else:
        ret = 0,0
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
