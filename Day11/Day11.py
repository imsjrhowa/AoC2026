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

def process(ACC, opps):

    for line in opps:
        op1 = line[0]
        op2 = line[1]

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
    # https://dev.to/yorek/aoc-2026-day-11-sprawling-warehouse-58l5
    ret = 0

    def merge_ranges(ranges):
        if not ranges:
            return []

        sorted_ranges = sorted(ranges, key=lambda r: r[0])
        merged = [list(sorted_ranges[0])]

        for start, end in sorted_ranges[1:]:
            last_start, last_end = merged[-1]
            if start <= last_end + 1:          # overlaps or touches (e.g. [1, 10] & [11, 12])
                merged[-1][1] = max(last_end, end)
            else:
                merged.append([start, end])

        return merged

# 1acc = acc + 48 if acc < 460		
# 2acc = 1538 - acc					    [1495, 1503] ![2322, 2337] 
# 3acc = 2109 - acc if acc > 1055       [35,43] ![-784,-799]
# 4acc = acc + 513					    [2066, 2074], [2893, 2908] 23
# 5acc = acc + -8 if acc > 1554		    [1553, 1561], [2380, 2395] 
# 6acc = 3937 - acc					    [1553,1557] [2380,2382] [2384,2387] 11
# 7acc = 4773 - acc if acc > 2385		[2380,2382] [2384,2387] 7
# 8acc = acc + 1 if acc > 2380		    [2380,2382] [2384,2386] 6
# 9acc = 4765 - acc if acc < 2382		4765 - 2380 = [2380, 2381] [2384, 2385] 4
# 10acc = acc + -1 if acc < 2384		do nothing no numbers are lower then 2384
# 11acc = 4769 - acc if acc < 2385	    4769 - 2385 = [2384, 2385] 2
# 12acc = acc + -359					2026 + 359  = [2385, 2385] 1


    v1=[1553+513,1561+513] 
    v2=[2380+513,2390+513] 
    v3=[2384+513,2395+513]

    merged = merge_ranges( [[1553,1557], [2380,2382], [2384,2387]] )
    print(merged)

    v1 = [2066, 2074]
    v2 = [2893, 2908]

    ret = v1[1]-v1[0]
    ret += v2[1]-v2[0]


    print(2109 - 2066)
    print(2109 - 2074)
    print(2109 - 2893)
    print(2109 - 2908)


    print(1538 - 35)
    print(1538 - 43)
    print(1538 - -784)
    print(1538 - -799)


    v1 = [1495, 1503] 
    ret = v1[1]-v1[0]


    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))

