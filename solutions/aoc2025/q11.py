"""
--- Day 11: Reactor ---
https://adventofcode.com/2025/day/11
"""

from aocd import data
from solutions.autoparse import parsed
from collections import defaultdict
from functools import cache

d = parsed(data)
if d != data:
    print(d)
    print(f"{parsed.n_bytes} bytes/{parsed.n_lines} lines, parsed by {parsed.parser}")

a = b = 0

grid = defaultdict(list)
grid.clear()

for line in d:
    splitted = line.split(": ")
    grid[splitted[0]].extend(splitted[1].split())


@cache
def count_paths(current, target):
    if current == target:
        return 1
    path_count = 0
    for neighbor in grid[current]:
        path_count += count_paths(neighbor, target)
    return path_count


print("answer_a:", count_paths("you", "out"))
path1 = (
    count_paths("svr", "dac") * count_paths("dac", "fft") * count_paths("fft", "out")
)
path2 = (
    count_paths("svr", "fft") * count_paths("fft", "dac") * count_paths("dac", "out")
)
b = path1 + path2
print("answer_b:", b)

# from aocd import submit; submit(a)
