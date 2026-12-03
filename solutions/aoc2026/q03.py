"""
--- Day 3: Foggy Forest ---
https://adventofcode.com/2026/day/3
"""

from aocd import data

from solutions.autoparse import grid

d = grid(data)
found_many = 0
corners = {}
for x in range(len(d)):
    print(x)
    row = d[x]
    for y in range(len(row)):
        if d[x][y] == "#":
            print("found a corner")
            for distance in range(1, len(d) + 1):
                try:
                    if (
                        d[x + distance][y] == "#"
                        and d[x + distance][y + distance] == "#"
                        and d[x][y + distance] == "#"
                    ):
                        found_many += 1
                except:
                    continue


print("answer_a:", found_many)

points = {
    (x, y) for x, row in enumerate(d) for y, value in enumerate(row) if value == "#"
}

found_many = 0

for x, y in points:
    for dx in range(-len(d), len(d)):
        for dy in range(-len(d[0]), len(d[0])):
            if dx == 0 and dy == 0:
                continue

            p2 = (x + dx, y + dy)
            p3 = (x - dy, y + dx)
            p4 = (x + dx - dy, y + dy + dx)

            if p2 in points and p3 in points and p4 in points:
                found_many += 1

print("answer_b:", found_many // 4)
