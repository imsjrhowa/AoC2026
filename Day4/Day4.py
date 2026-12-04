# AoC 2026 Day 4
#Challenge 1 = 8142
#Challenge 2 = 1799

import sys
import os

def find_pattern(s):

    n = len(s)
    for p in range(1, n + 1):
        pattern = []
        valid = True
        
        for offset in range(p):

            chars = set()

            for i in range(offset, n, p):
                current_char = s[i]
        
                if current_char != '?':
                    chars.add(current_char)
            
            if len(chars) > 1:
                valid = False
                break

            if chars:
                for first_char in chars:
                    pattern.append(first_char)
                    break
            else:
                pattern.append('r')                
            
        if valid:
            return "".join(pattern)
            
    return ""

def process(line):

    if all(c == '?' for c in line):
        return 1

    c = line.replace('?',"")
    if len(set(c)) == 1:
        return 1

    return len(find_pattern(line))

def p1(f):
    ret = 0

    for line in f:
        ret += process(line.strip())

    return ret

with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))


def p2(f):
    ret = 0

    full_barcode = ""

    for line in f:
        full_barcode += line.strip()

    ret += process(full_barcode)

    return ret

with open(os.path.join(sys.path[0], "wes.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
