# AoC 2026 Day 11
#Challenge 1 = 1997740
#Challenge 2 = 

import sys
import os
import math

from concurrent.futures import ThreadPoolExecutor
import time
from concurrent.futures import ProcessPoolExecutor


def p1(f):
    ret = 0

    ACC = 2026
    
    for line in f:
        _,v2 = line.strip().split(" = ")
        
        if "if" in v2:
            r1,r2 = v2.split(" if ")
        else:
            r1 = v2
            r2 = ""

        op1 = r1.split(" ")
        op2 = r2.split(" ")

        execute = False
        if len(op2) > 1:
            if op2[1] == '<':
                if ACC < int(op2[2]):
                    execute = True
            else:
                if ACC > int(op2[2]):
                    execute = True
        else:
            execute = True

        if execute:
            if op1[0] == 'acc':
                ACC = ACC + int(op1[2])
            else:
                ACC = int(op1[0]) - ACC

    ret = ACC

    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def process(ACC, f):

    for line in f:
        _,v2 = line.strip().split(" = ")
    
        if "if" in v2:
            r1,r2 = v2.split(" if ")
        else:
            r1 = v2
            r2 = ""

        op1 = r1.split(" ")
        op2 = r2.split(" ")

        execute = False
        if len(op2) > 1:
            if op2[1] == '<':
                if ACC < int(op2[2]):
                    execute = True
            else:
                if ACC > int(op2[2]):
                    execute = True
        else:
            execute = True

        if execute:
            if op1[0] == 'acc':
                ACC = ACC + int(op1[2])
            else:
                ACC = int(op1[0]) - ACC

    return ACC == 2026

def p2(f):
    ret = 0

    program = []

    for line in f:
        program.append(line)
    # 0,999999          = 0
    # 1000000,2000000   = 2260
    # 2000001,3000000   = 999999
    # 3000001,4000000   = 999999
    # 4000001,5000000   = 999999
    # 5000001,6000000   = 999999
    # 6000001,7000000   = 999999
    # 7000001,8000000   = 999999
    # 8000001,9000000   = 999999
    # 9000001,10000000  = 999999
    # 10000001,11000000 = 999999
    # 11000001,12000000 = 999999
    # 12000001,13000000 = 999999
    # 13000001,15000000 = 1999999
    # 15000001,17000000 = 1999999
    # 17000001,19000000 = 1999999
# 1539000000,1559000000 = 20000000
# 2554720000,2555160000 = 440000
 #2555160000,2555600000 = 293770
    #2580820000
# 2955600000,4955600000,10000    = 197926
# 4955600000,5955600000,10000    = 76891
#5955600000,6955600000,10000     = 100000
    # for i in range(5955600000,6955600000,10000):
    #     if process(i,program):
    #         ret += 1
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))

