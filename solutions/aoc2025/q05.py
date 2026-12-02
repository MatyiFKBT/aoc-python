"""
--- Day 5: Cafeteria ---
https://adventofcode.com/2025/day/5
"""

from aocd import data
from solutions.autoparse import parsed
import logging

logging.basicConfig(level=logging.DEBUG)
d = parsed(data)
intervals, ids = d

a = b = 0

"""
basic solution that works for sample input, but is too slow for full input
for interval in intervals:
    start, end = interval.split("-")
    start_id = int(start)
    end_id = int(end)
    for id_ in range(start_id, end_id + 1):
        good_ids.add(id_)
for id_ in ids:
    if int(id_) in good_ids:
        a += 1
"""

# Parse intervals into list of (start, end) tuples
interval_ranges = []
for interval in intervals:
    start, end = interval.split("-")
    interval_ranges.append((int(start), int(end)))

# Check each ID against intervals
for id_ in ids:
    id_num = int(id_)
    # Check if id falls within any interval
    is_good = any(start <= id_num <= end for start, end in interval_ranges)
    if is_good:
        a += 1

print("answer_a:", a)

# good_ids_b = set()
# for start, end in interval_ranges:
#     for id_ in range(start, end + 1):
#         good_ids_b.add(id_)

sorted_intervals = sorted(interval_ranges)
merged = []

for start, end in sorted_intervals:
    if merged and start <= merged[-1][1] + 1:
        # Overlapping or adjacent - merge with previous interval
        merged[-1] = (merged[-1][0], max(merged[-1][1], end))
    else:
        # Non-overlapping - add as new interval
        merged.append((start, end))
print(len(merged))
# Count total unique IDs across merged intervals
b = sum(end - start + 1 for start, end in merged)
print(merged)

print("answer_b:", b)
