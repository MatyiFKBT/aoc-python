"""
--- Day 9: Movie Theater ---
https://adventofcode.com/2025/day/9
"""

import logging
from itertools import combinations
from shapely.geometry import Polygon
from shapely.prepared import prep

from aocd import data


logging.basicConfig(level=logging.DEBUG)

rows = data.splitlines()
a = b = 0


def calculate_area(p1: tuple[int, int], p2: tuple[int, int]) -> int:
    """Calculate rectangle area including both corners."""
    return (abs(p2[0] - p1[0]) + 1) * (abs(p2[1] - p1[1]) + 1)


tiles = [tuple(map(int, line.split(","))) for line in data.splitlines() if line]

polygon = Polygon(tiles)
prepared_polygon = prep(polygon)

max_area = 0
for p1, p2 in combinations(tiles, 2):
    area = calculate_area(p1, p2)
    if area <= max_area:
        continue

    rect = Polygon(
        [
            (p1[0], p1[1]),
            (p1[0], p2[1]),
            (p2[0], p2[1]),
            (p2[0], p1[1]),
        ]
    )
    if prepared_polygon.covers(rect):
        max_area = area

print("answer_a:", max(calculate_area(p1, p2) for p1, p2 in combinations(tiles, 2)))
print("answer_b:", max_area)
