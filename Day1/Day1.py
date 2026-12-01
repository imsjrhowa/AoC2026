# AoC 2026 Day 1
#Challenge 1 = 164978112
#Challenge 2 = 115458408

import sys
import os
from collections import Counter

def p1(f):
    ret = 0
    numbers = {}

    for line in f:
        v = int(line.strip())
        if v in numbers:
            numbers[v] = numbers[v] + 1
        else:
            numbers[v] = 1
        
    top_items = Counter(numbers).most_common(3)
    keys = list(top_items)
    ret = keys[0][0] * keys[1][0] * keys[2][0]
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0
    numbers = {}

    for line in f:
        v = int(line.strip())
        if v in numbers:
            numbers[v] = numbers[v] + 1
        else:
            numbers[v] = 1
        
    top_items = Counter(numbers).most_common()[:-4:-1]
    keys = list(top_items)
    ret = keys[0][0] * keys[1][0] * keys[2][0]
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
