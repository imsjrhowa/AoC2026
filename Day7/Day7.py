# AoC 2026 Day 7
#Challenge 1 = 
#Challenge 2 = 

import sys
import os
from collections import deque
from dataclasses import dataclass, field
from typing import Any, List

# A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B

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


def p2(f):
    ret = 0
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
