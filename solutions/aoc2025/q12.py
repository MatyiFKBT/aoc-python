"""
--- Day 12: Christmas Tree Farm ---
https://adventofcode.com/2025/day/12
"""

from aocd import data
from solutions.autoparse import parsed
from collections import Counter, defaultdict, deque
import logging

logging.basicConfig(level=logging.DEBUG)
a = b = 0

d = data.strip().split("\n\n")
shape_chunks = d[:-1]
region_chunks = d[-1]

shapes = []
for chunk in shape_chunks:
    shape_lines = "".join(chunk.splitlines()[1:])
    flattened_shape = shape_lines.replace("\n", "")

    bitmask = int(flattened_shape.translate(str.maketrans({"#": "1", ".": "0"})), 2)
    area = flattened_shape.count("#")
    shapes.append((bitmask, area))

print(shapes)


def is_region_valid(region: str, shapes: list[tuple[int, int]]) -> bool:
    dimensions_str, requirements_str = region.split(": ")
    width, height = dimensions_str.split("x")

    available_area = int(width) * int(height)
    # requirements = [int(r) for r in requirements_str.split(" ")]
    requirements = list(map(int, requirements_str.split(" ")))
    required_area = sum(count * shape[1] for count, shape in zip(requirements, shapes))
    if required_area > available_area:
        return False
    return True


# valid_region_count = sum(
#     is_region_valid(region, shapes) for region in region_chunks.split("\n")
# )

valid_region_count = 0
for region in region_chunks.split("\n"):
    print(region)
    if is_region_valid(region, shapes):
        valid_region_count += 1
print("answer_a:", valid_region_count)
print("answer_b:", b)

# from aocd import submit; submit(a)
