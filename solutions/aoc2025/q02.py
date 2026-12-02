"""
--- Day 2: Gift Shop ---
https://adventofcode.com/2025/day/2
"""

from aocd import data
from solutions.autoparse import parsed
import logging

logging.basicConfig(level=logging.DEBUG)
log = logging.getLogger(__name__)

d = parsed(data)
if d != data:
    print(d)
    print(f"{parsed.n_bytes} bytes/{parsed.n_lines} lines, parsed by {parsed.parser}")


a = b = 0
for row in d:
    start, end = row.split("-")
    for i in range(int(start), int(end) + 1):
        loid = len(str(i)) // 2  # length of ID / 2
        sid = str(i)  # ID converted to string
        first_half = sid[:loid]
        second_half = sid[loid:]
        if first_half == second_half:
            log.debug(f"Invalid id found: {first_half=},{second_half=}")
            a += int(sid)
            b += int(sid)
        else:
            for i in range(1, loid + 1):
                if sid[:i] * (len(sid) // i) == sid:
                    log.debug(f"Invalid id found: {sid=},{i=}")
                    b += int(sid)
                    break


print("answer_a:", a)
print("answer_b:", b)

# from aocd import submit; submit(a)
