"""
--- Day 10: Factory ---
https://adventofcode.com/2025/day/10
"""

from aocd import data
from solutions.autoparse import parsed
from collections import Counter, defaultdict, deque
import logging

logging.basicConfig(level=logging.DEBUG)
log = logging.getLogger("aoc2025q10")
machines = data.splitlines()
a = b = 0

for machine in machines:
    _goal = machine.split("]")[0].replace("[", "")
    goal_indexes = [i for i, c in enumerate(_goal) if c == "#"]
    buttons = machine.split("]")[1].strip().split()[:-1]

    log.debug(f"Machine goal: {goal_indexes}")
    log.debug(f"Button presses: {buttons}")
print("answer_a:", a)
print("answer_b:", b)

# from aocd import submit; submit(a)
