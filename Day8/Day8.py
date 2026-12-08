# AoC 2026 Day 8
#Challenge 1 = rdmrwmhvrwbqhvrd
#Challenge 2 = dmbqrvrdmbqhvwrd

import sys
import os

def generate_password(seed, password_start, password_length):
    s = seed
    step = 1

    required_length = password_start + password_length - 1

    while len(s) < required_length:
        substring = s[step - 1: step - 1 + step]
        if not substring:  # Prevents an infinite loop if s runs out of characters
            break
        
        s += substring[::-1]
        step += 1
    
    return s[password_start - 1:password_start - 1 + password_length]

def p1(f):
    ret = 0
    ret  = generate_password("bdmwrvhq",  1514, 16)
    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 1 = ",p1(f))

def get_char(seed, target):

    n = 0
    length = len(seed)

    while length <= target:
        n += 1
        length += n

    while n > 0:
        previous_length = length - n

        if target >= previous_length:
            target = (((2 * n) - 2) + previous_length) - target

        length = previous_length
        n -= 1

    if target > len(seed) or target < 0:
        print("error")

    return seed[target]

def generate_password_part2(seed, password_start, password_length):
    chars = []
    start = password_start - 1
    end = start + password_length

    for i in range(start, end):
        char = get_char(seed, i)
        chars.append(char)

    return ''.join(chars)
    
def p2(f):
    ret = 0
    ret  = generate_password_part2("bdmwrvhq", 100000000000000+1514, 16)
    #ret = generate_password_part2( "abcde", 100000000000000+60, 8 )

    return ret

with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
    print("Challenge 2 = ",p2(f))
