"""
--- Day 4: Printing Department ---
https://adventofcode.com/2025/day/4
"""

from aocd import data
from solutions.autoparse import parsed

d = parsed(data)

a = b = 0
papers = set()
for row_idx, row in enumerate(d):
    for col_idx, col in enumerate(row):
        if row[col_idx] == "@":
            papers.add((row_idx, col_idx))


# -> now paper is a set of all coordinates with "@" symbols
def count_neighbors(x: int, y: int, papers: set) -> int:
    count = 0
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if (nx, ny) in papers:
                count += 1
    return count


for x, y in papers:
    _a = count_neighbors(x, y, papers)
    if _a < 4:
        a += 1

# part 2
are_we_still_going = True
while are_we_still_going:
    to_remove = set()
    for x, y in papers:
        _b = count_neighbors(x, y, papers)
        if _b < 4:
            to_remove.add((x, y))
    if not to_remove:
        are_we_still_going = False
    papers -= to_remove
    b += len(to_remove)

print("answer_a:", a)
print("answer_b:", b)

# from aocd import submit; submit(a)
