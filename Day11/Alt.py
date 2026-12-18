import re
import sys
import os

def parse_instructions(lines):
    instructions = []
    pattern = re.compile(
        r"acc = (acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?"
    )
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
    valid = [(lo, hi) for lo, hi in intervals if lo <= hi]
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
    instructions = parse_instructions(lines)
    intervals = [(target, target)]

    for op, x, cmp_op, y in reversed(instructions):
        next_intervals = []
        for lo, hi in intervals:
            # 1. Branch where the instruction executed
            if op == "add":
                inv_lo, inv_hi = lo - x, hi - x
            else:  # op == "sub": f(acc) = x - acc -> f^-1(out) = x - out
                inv_lo, inv_hi = x - hi, x - lo

            if cmp_op is None:
                next_intervals.append((inv_lo, inv_hi))
            elif cmp_op == "<":
                # Executed only if preimage < y
                next_intervals.append((inv_lo, min(inv_hi, y - 1)))
                # 2. Skipped branch: preimage >= y (value unchanged)
                next_intervals.append((max(lo, y), hi))
            elif cmp_op == ">":
                # Executed only if preimage > y
                next_intervals.append((max(inv_lo, y + 1), inv_hi))
                # 2. Skipped branch: preimage <= y (value unchanged)
                next_intervals.append((lo, min(hi, y)))

        intervals = merge_intervals(next_intervals)

    return sum(hi - lo + 1 for lo, hi in intervals)

if __name__ == "__main__":
    with open(os.path.join(sys.path[0], "sample.txt"), "r") as f:
        print("Challenge 2 = ",p2(f.readlines()))
