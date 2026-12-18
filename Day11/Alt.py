import re
import sys
import os


def parse_instruction_no_regex(line):
    # 1. Must start with "acc = "
    if not line.startswith("acc = "):
        return None
    
    # Remove the "acc = " prefix
    rest = line[6:]
    
    # 2. Check for the optional " if " condition at the end
    operator = None
    cond_val = None
    
    if " if " in rest:
        # Split into the math expression and the condition
        parts = rest.split(" if ")
        if len(parts) != 2:
            return None
        expr_part, cond_part = parts
        
        # Validate the condition format: "acc < N" or "acc > N"
        cond_tokens = cond_part.split(" ")
        if len(cond_tokens) != 3 or cond_tokens[0] != "acc" or cond_tokens[1] not in ("<", ">"):
            return None
        
        operator = cond_tokens[1]
        try:
            int(cond_tokens[2]) # Verify it's a valid integer (handles negatives too)
            cond_val = cond_tokens[2]
        except ValueError:
            return None
    else:
        expr_part = rest

    # 3. Parse the math expression: either "acc + N" or "N - acc"
    expr_tokens = expr_part.split(" ")
    if len(expr_tokens) != 3:
        return None
        
    add_val = None
    sub_from_val = None
    
    if expr_tokens[0] == "acc" and expr_tokens[1] == "+":
        try:
            int(expr_tokens[2])
            add_val = expr_tokens[2]
        except ValueError:
            return None
    elif expr_tokens[1] == "-" and expr_tokens[2] == "acc":
        try:
            int(expr_tokens[0])
            sub_from_val = expr_tokens[0]
        except ValueError:
            return None
    else:
        return None

    # Returns the exact same 5-group structure as the regex
    return (expr_part, add_val, sub_from_val, operator, cond_val)

def parse_instructions_noregx(lines):
    instructions = []
    for line in lines:
        line = line.strip()
        if not line:
            continue

        m = parse_instruction_no_regex(line)
        
        if m[1] is not None:
            op, x = "add", int(m[1])
        else:
            op, x = "sub", int(m[2])
        
        cmp_op = m[3]
        
        if m[4] is not None:
            y = int(m[4]) 
        else:
            y = None
        
        instructions.append((op, x, cmp_op, y))

    return instructions



def parse_instructions(lines):
    instructions = []
    pattern = re.compile( r"acc = (acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?" )
    for line in lines:
        line = line.strip()
        if not line:
            continue
        m = pattern.fullmatch(line)
        if m.group(2) is not None:
            op, x = "add", int(m.group(2))
        else:
            op, x = "sub", int(m.group(3))
        cmp_op = m.group(4)
        y = int(m.group(5)) if m.group(5) is not None else None
        instructions.append((op, x, cmp_op, y))
    return instructions

def merge_intervals(intervals):
    valid = []
    for lo, hi in intervals:
        if lo <= hi:
            valid.append((lo, hi))

    if not valid:
        return []
    
    valid.sort()
    
    merged = [valid[0]]
    
    for lo, hi in valid[1:]:
        prev_lo, prev_hi = merged[-1]
        
        if lo <= prev_hi + 1:  # Merge overlapping or adjacent integer ranges
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))
    
    return merged

def p2(lines, target=2026):
    
    #instructions = parse_instructions(lines)
    instructions = parse_instructions_noregx(lines)
    intervals = [(target, target)]

    for op, x, cmp_op, y in reversed(instructions):
        next_intervals = []
        for lo, hi in intervals:
            # 1. Branch where the instruction executed
            if op == "add":
                inv_lo = lo - x
                inv_hi = hi - x
            else:  # op == "sub": f(acc) = x - acc -> f^-1(out) = x - out
                inv_lo = x - hi
                inv_hi = x - lo

            if cmp_op is None:
                next_intervals.append((inv_lo, inv_hi))

            elif cmp_op == "<":
                # Executed only if preimage < y
                next_intervals.append((inv_lo, min(inv_hi, y - 1)))
                # Skipped branch: preimage >= y (value unchanged)
                next_intervals.append((max(lo, y), hi))

            elif cmp_op == ">":
                # Executed only if preimage > y
                next_intervals.append((max(inv_lo, y + 1), inv_hi))
                # Skipped branch: preimage <= y (value unchanged)
                next_intervals.append((lo, min(hi, y)))

            else:
                print("ERROR")

        intervals = merge_intervals(next_intervals)

    return sum(hi - lo + 1 for lo, hi in intervals)

if __name__ == "__main__":
    with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
        print("Challenge 2 = ",p2(f.readlines()))
