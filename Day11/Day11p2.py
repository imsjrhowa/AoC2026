# AoC 2026 Day 11
#Challenge 1 = 1997740
#Challenge 2 = 

import sys
import os
import time
from concurrent.futures import ProcessPoolExecutor

def parse_program(f):
    program = []

    for line in f:
        _, v2 = line.strip().split(" = ")

        if " if " in v2:
            r1, r2 = v2.split(" if ")
        else:
            r1, r2 = v2, ""

        op1 = r1.split()
        op2 = r2.split()

        if op1[0] == "acc":
            operation = ("acc", int(op1[2]))
        else:
            operation = ("other", int(op1[0]))

        if len(op2) > 1:
            condition = (op2[1], int(op2[2]))
        else:
            condition = None

        program.append((operation, condition))

    return program


def thread_process(ACC, program):

    for operation, condition in program:

        execute = True

        if condition:
            operator, value = condition

            if operator == '<':
                execute = ACC < value
            else:
                execute = ACC > value

        if execute:
            op, value = operation

            if op == "acc":
                ACC += value
            else:
                ACC = value - ACC

    return ACC == 2026


def thread_block(v):
    minimum, maximum, program = v

    start_time = time.time()
    ret = 0

    for i in range(minimum, maximum):
        if thread_process(i, program):
            ret += 1

    elapsed = time.time() - start_time

    print(
        f"Completed {minimum:,} - {maximum-1:,} | "
        f"Matches: {ret:,} | "
        f"Time: {elapsed:.2f}s",
        flush=True
    )

    return ret

def make_chunks(start, end, chunk_size, program):
    chunks = []

    for i in range(start, end, chunk_size):
        chunks.append((
            i,
            min(i + chunk_size, end),
            program
        ))

    return chunks

def p3(f):

    program = parse_program(f)
    # 0, 6955600000 = 6676408309
    # 6955600001, 13911200000 = 6884132200

    areas  = make_chunks(6955600000, 13911200000, 1000000, program)

    with ProcessPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(thread_block, areas))

    print(results)

    return sum(results)    

if __name__ == '__main__':
    with open(os.path.join(sys.path[0], "input.txt"), "r") as f:
        print("Challenge 3 = ",p3(f))

