"""
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
"""

import operator

from aocd import data

from solutions.autoparse import rows

rows = rows(data)
a = b = 1

occurences = {}
for row in rows:
    if row not in occurences:
        occurences[row] = 1
    else:
        occurences[row] += 1

nums = sorted(occurences.items(), key=operator.itemgetter(1), reverse=True)[:3]
nums = [x[0] for x in nums]

for num in nums:
    a *= int(num)

print("answer_a:", a)


nums2 = sorted(occurences.items(), key=operator.itemgetter(1), reverse=True)[-3:]
nums2 = [x[0] for x in nums2]
for num in nums2:
    b *= int(num)

print("answer_b:", b)
