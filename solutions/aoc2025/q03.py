"""
--- Day 3: Lobby ---
https://adventofcode.com/2025/day/3
"""

import logging

from aocd import data

from solutions.autoparse import parsed

d = parsed(data)

logging.basicConfig(level=logging.DEBUG)
log = logging.getLogger(__name__)


def get_max(line, d=2):
    s = []
    i = 0
    line = str(line)
    while d:
        log.debug(f"line={line}, i={i}, d={d}, s={s}")
        log.debug(f"considering line segment: {line[i : 1 - d or None]}")
        m = max(line[i : 1 - d or None])
        log.debug(f"max in segment: {m}")
        s.append(m)
        log.debug(f"found {m} at index {line.index(m, i)}")
        i = line.index(m, i) + 1
        d -= 1
        log.debug(f"next i={i}, d={d}, s={s}")
    return int("".join(str(x) for x in s))


print("answer_a:", sum(get_max(line) for line in d))
print("answer_b:", sum(get_max(line, 12) for line in d))

# from aocd import submit; submit(a)
