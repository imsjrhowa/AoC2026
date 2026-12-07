# AoC 2026 Day 5
#Challenge 1 = 27045
#Challenge 2 = 40365486

import sys
import os
import itertools
import math
from collections import deque

def evaluate(val, btn):
    if btn == "[9]":        
        return val * 10 + 9
    elif btn == "[6]":
        return val * 10 + 6
    elif btn == "[4]":
        return val * 10 + 4
    elif btn == "[*9]":
        return val*9
    elif btn == "[*7]":
        return val*7
    elif btn == "[/2]":
        return math.floor(val // 2)
    elif btn == "[1->9]":        
        return int(str(val).replace('1', '9'))
    elif btn == "[0->9]":
        return int(str(val).replace('0', '9'))        
    elif btn == "[oct]":
        return int(oct(val)[2:])
    elif btn == "[bksp]":        
        return val // 10
    return None


def p1(f):
    ret = 0

    #items = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
    items = ["[4]", "[*9]", "[6]", "[/2]", "[1->9]", "[*7]", "[0->9]", "[oct]", "[bksp]"]
    
    all_sequences = [
    "".join(p)
      for length in range(1, 4)
        for p in itertools.product(items, repeat=length)
    ]

    val = 0
    found = []
    for seq in all_sequences:
        if seq != None:

            elements = seq.replace("][", "]|[").split("|")            
        
            for i in range(len(elements)):
                val = evaluate(val, elements[i])
                if val == None:
                    break
                    
            if val != None and val not in found:
                found.append(val)
                ret += int(val)
            val = 0

    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))

buttons = {
    '[4]': lambda x: x * 10 + 4,
    '[*9]': lambda x: x * 9,
    '[6]': lambda x: x * 10 + 6,
    '[/2]': lambda x: x // 2, # verified this rounds down
    '[1->9]': lambda x: int(str(x).replace('1', '9')),
    '[*7]': lambda x: x * 7,
    '[0->9]': lambda x: int(str(x).replace('0', '9')),
    '[oct]': lambda x: int(oct(x)[2:]),
    '[bksp]': lambda x: x // 10,
}

def findAll(start_val):

  queue = deque([start_val])
  visited = {start_val: []}

  while queue:
    current_val = queue.popleft()

    for btn_name, operation in buttons.items():

        try:
            next_val = operation(current_val)
        except (ValueError, TypeError, OverflowError): # capture all the bad..
            continue

        if not (isinstance(next_val, int) and 0 <= next_val <= 9999):
            continue
      
        if next_val not in visited:
            visited[next_val] = visited[current_val] + [btn_name]
            queue.append(next_val)

  return visited

def p2(f):
    ret = 0
    reachable = findAll(0)
    ret = sum(reachable.keys())
    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
