"""
--- Day 8: Word Pass ---
https://adventofcode.com/2026/day/8
"""

from aocd import data
from solutions.autoparse import parsed
from collections import Counter, defaultdict, deque

d = parsed(data)
a = b = 0

seed = d[0].split(" ")[1]
pw_start = int(d[1].split(" ")[2]) - 1
pw_length = int(d[2].split(" ")[2])

characters = list(seed)
i = 0
while len(characters) < pw_start + pw_length:
    amount = i + 1
    new_chars = characters[i : i + amount]
    print(new_chars)
    new_chars.reverse()
    characters = characters + new_chars

    i += 1

print("answer_a:", "".join(characters[pw_start : pw_start + pw_length]))

pw_start += 100000000000000

characters = list(seed)
i = 0
while len(characters) < pw_start + pw_length:
    amount = i + 1
    new_chars = characters[i : i + amount]
    print(new_chars)
    new_chars.reverse()
    characters = characters + new_chars

    i += 1

print("answer_b:", "".join(characters[pw_start : pw_start + pw_length]))
# from aocd import submit; submit(a)
