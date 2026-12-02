"""
--- Day 1: Report Repair ---
https://adventofcode.com/2020/day/1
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
a = b = 0
c = Counter(int(x) for x in d)

for row in d:
    for row2 in d:
        n1 = int(row)
        n2 = int(row2)
        if n1 + n2 == 2020:
            a = n1*n2
for z in list(c):
    c[z] -= 1
    # for row in  /
print("answer_a:", a)
print("answer_b:", b)

# from aocd import submit; submit(a)
