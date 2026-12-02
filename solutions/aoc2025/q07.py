"""
--- Day 7: Laboratories ---
https://adventofcode.com/2025/day/7
"""

from aocd import data
from solutions.autoparse import parsed
from collections import Counter, defaultdict, deque
import logging

logging.basicConfig(level=logging.DEBUG)
d = parsed(data)
if d != data:
    print(d)
    print(f"{parsed.n_bytes} bytes/{parsed.n_lines} lines, parsed by {parsed.parser}")
l = logging.debug

a = b = 0

w = len(d[0])
l(f"{w=}")
beams = [0] * w
l(beams)
beams[d[0].index("S")] += 1  # start position
splitters = [{i for i, x in enumerate(line) if x == "^"} for line in d[2::2]]

for idx in splitters:
    new_beams = [0] * w
    for i, count in enumerate(beams):
        if count == 0:
            continue
        if i in idx:
            a += 1
            new_beams[i - 1] += count
            new_beams[i + 1] += count
        else:
            new_beams[i] += count
    beams = new_beams

print("answer_a:", a)
print("answer_b:", sum(beams))

# from aocd import submit; submit(a)
