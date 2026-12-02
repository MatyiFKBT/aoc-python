"""
--- Day 1: Secret Entrance ---
https://adventofcode.com/2025/day/1
"""

from aocd import data
from solutions.autoparse import parsed

d = parsed(data)

i = 50
a = b = 0
for row in d:
    prev_i = i
    direction = row[0]
    amount = int(row[1:]) if direction == "R" else -int(row[1:])
    # i = i+amount
    d_sign = -1 if amount < 0 else 1
    q, n = divmod(amount, d_sign * 100)
    b += q  # hanyszor
    for _ in range(abs(n)):
        i += d_sign
        b += i % 100 == 0
    i %= 100
    if i == 0:
        a += 1

print("answer_a:", a)
print("answer_b:", b)

# from aocd import submit; submit(a)
# from aocd import submit; submit(b)
