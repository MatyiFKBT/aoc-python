"""
--- Day 2: Dive! ---
https://adventofcode.com/2021/day/2
"""

from aocd import data
from solutions.autoparse import parsed
from collections import Counter, defaultdict, deque
d = parsed(data)
if d != data:
    print(d)
    print(f"{parsed.n_bytes} bytes/{parsed.n_lines} lines, parsed by {parsed.parser}")

# import numpy as np
# import networkx as nx
# from aoc_wim.zgrid import ZGrid; grid = ZGrid(data)
# from aoc_wim import stuff

# import logging; logging.basicConfig(level=logging.DEBUG)
hori = 0
depth = 0
for line in d.splitlines():
    print(line)
    dir, X = line.split()
    X = int(X)
    if dir == "forward":
        hori += X
    elif dir == "up":
        depth -= X
    elif dir == "down":
        depth += X

print("answer_a:", hori*depth )

hori = 0
depth = 0
aim = 0

for line in d.splitlines():
    print(line)
    dir, X = line.split()
    X = int(X)
    if dir == "forward":
        hori += X
        depth += aim * X
    elif dir == "up":
        aim -= X
    elif dir == "down":
        aim += X


print("answer_b:", hori*depth)

# from aocd import submit; submit()
