"""
--- Day 7: Lava Flows ---
https://adventofcode.com/2026/day/7
"""

from aocd import data

from solutions.autoparse import rows

# data = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B"""
d = rows(data)


def parse_coords(coords):
    return tuple(int(num) for num in coords.split(","))


values = {}


def parse_row(row):
    parts = row.split()
    match parts[2]:
        case "at":
            return "at", parts[0], parse_coords(parts[3])
        case "between":
            return "between", parts[0], parts[3], parts[5]
        case _:
            return "is", parts[0], parse_coords(parts[2]), parts[4]


while "SHOVEL" not in values:
    for row in d:
        parsed_row = parse_row(row)
        if parsed_row[1] in values:
            continue
        match parsed_row:
            case "at", a, coords:
                values[a] = coords
            case "is", a, (dx, dy), b if b in values:
                x, y = values[b]
                values[a] = (x + dx, y + dy)
            case "between", a, b, c if b in values and c in values:
                x1, y1 = values[b]
                x2, y2 = values[c]
                values[a] = ((x1 + x2) // 2, (y1 + y2) // 2)

print("answer_a:", ",".join(str(x) for x in values["SHOVEL"]))
# print("answer_b:", ",".join(str(x) for x in values["X"]))
