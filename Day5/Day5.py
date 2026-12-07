# AoC 2026 Day 5
#Challenge 1 = 
#Challenge 2 = 

import sys
import os
import itertools
import math
import json
from itertools import chain, permutations

# def apply_button(val, btn):
#     if btn == "[9]":
#         return int(str(val) + "9") if val != 0 else 9
#     elif btn == "[6]":
#         return int(str(val) + "6") if val != 0 else 6
#     elif btn == "[4]":
#         return int(str(val) + "4") if val != 0 else 4
#     elif btn == "[*9]":
#         return val*9
#     elif btn == "[*7]":
#         return val*7
#     elif btn == "[/2]":
#         return math.floor(val // 2)
#     elif btn == "[1->9]":
#         s = str(val).replace("1", "9")
#         return int(s) if int(s) != val else None   # Invalid if nothing changed!
#     elif btn == "[0->9]":
#         s = str(val).replace("0", "9")
#         return int(s) if int(s) != val else None   # Invalid if nothing changed!
#     elif btn == "[oct]":
#         return int(oct(val)[2:]) if val >= 0 else None
#     elif btn == "[bksp]":
#         s = str(val)[:-1]
#         return int(s) if s else 0
#     return None

# def build():
#     start_val = 0  # Change this to your level's starting number
    
#     buttons = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
#     #buttons = ["[4]", "[*9]", "[6]", "[/2]", "[1->9]", "[*7]", "[0->9]", "[oct]", "[bksp]"]
#     max_presses = 3

#     valid_sequences = [None]
#     queue = [([buttons[0]], apply_button(start_val, buttons[0]), {start_val})]
#     queue.append(([buttons[2]], apply_button(start_val, buttons[2]), {start_val}))
#     ret = 0
#     while queue:
#         path, curr_val, seen = queue.pop(0)
#         if curr_val is None or curr_val in seen:
#             continue

#         valid_sequences.append("".join(path))
        
#         if len(path) < max_presses:
#             new_seen = seen | {curr_val}
#             for b in buttons:
#                 queue.append((path + [b], apply_button(curr_val, b), new_seen))

#     for seq in valid_sequences:
#         print(seq)

#     return valid_sequences

def evaluate(val, btn):
    if btn == "9":
        return int(str(val) + "9") if val != 0 else 9
    elif btn == "6":
        return int(str(val) + "6") if val != 0 else 6
    elif btn == "4":
        return int(str(val) + "4") if val != 0 else 4
    elif btn == "*9":
        return val*9
    elif btn == "*7":
        return val*7
    elif btn == "/2":
        return math.floor(val // 2)
    elif btn == "1->9":
        s = str(val).replace("1", "9")
        return int(s) if int(s) != val else None   # Invalid if nothing changed!
    elif btn == "0->9":
        s = str(val).replace("0", "9")
        return int(s) if int(s) != val else None   # Invalid if nothing changed!
    elif btn == "oct":
        return int(oct(val)[2:]) if val >= 0 else None
    elif btn == "bksp":
        s = str(val)[:-1]
        return int(s) if s else 0
    return None

def checkSize(val):
    strVal = str(val)
    if len(strVal) > 4:
        return False

    return True

def evaluate_cap(val, btn):
    if btn == "9":
        return int(str(val) + "9") if val != 0 else 9
    elif btn == "6":
        return int(str(val) + "6") if val != 0 else 6
    elif btn == "4":
        return int(str(val) + "4") if val != 0 else 4
    elif btn == "*9":
        old = val
        val = val*9
        if checkSize(val):
            return val
        else:
            return old
    elif btn == "*7":
        old = val
        val = val*7
        if checkSize(val):
            return val
        else:
            return old
    elif btn == "/2":
        return math.floor(val // 2)
    elif btn == "1->9":
        s = str(val).replace("1", "9")
        return int(s) if int(s) != val else None   # Invalid if nothing changed!
    elif btn == "0->9":
        s = str(val).replace("0", "9")
        return int(s) if int(s) != val else None   # Invalid if nothing changed!
    elif btn == "oct":
        return int(oct(val)[2:]) if val >= 0 else None
    elif btn == "bksp":
        s = str(val)[:-1]
        return int(s) if s else 0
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

    for arr in all_sequences:
        print(json.dumps(arr))

    r = 0
    val = 0
    found = []
    for seq in all_sequences:
        if seq != None:

            elements = seq.strip("[]").split("][")
        
            for i in range(len(elements)):
                val = evaluate(val, elements[i])
                if val == None:
                    break
                    
            if val != None and val not in found:
                print(val, " ", elements)
                found.append(val)
                ret += int(val)
            val = 0

    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0

    items = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]
    #items = ["[4]", "[*9]", "[6]", "[/2]", "[1->9]", "[*7]", "[0->9]", "[oct]", "[bksp]"]

    all_sequences = [
    "".join(p)
      for length in range(1, len(items) +1)
        for p in itertools.product(items, repeat=length)
    ]

    #for arr in all_sequences:
    #    print(json.dumps(arr))

    r = 0
    val = 0
    found = []
    for seq in all_sequences:
        if seq != None:

            elements = seq.strip("[]").split("][")
        
            for i in range(len(elements)):
                val = evaluate(val, elements[i])
                if not checkSize(val):
                    print("Issue")
                if val == None:
                    break
                    
            if val != None and val not in found:
                print(val, " ", elements)
                found.append(val)
                ret += int(val)
            val = 0

    return ret

    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
