"""
--- Day 10: Factory ---
https://adventofcode.com/2025/day/10
"""

from aocd import data
from solutions.autoparse import parsed
from collections import Counter, defaultdict, deque
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("aoc2025q10")
machines = data.splitlines()
a = b = 0

for machine in machines:
    _goal = machine.split("]")[0].replace("[", "")
    light_on_goal_indexes = [i for i, c in enumerate(_goal) if c == "#"]
    lights = [0] * len(_goal)
    goal_indexes = set(light_on_goal_indexes)
    _buttons = machine.split("]")[1].strip().split()[:-1]
    # _joltage = machine.split("]")[-1].strip().split()[-1]  # that is in form { 1,2,3 }
    # _joltage_requirements = int(
    #     _joltage.replace("{", "").replace("}", "").strip()
    # )

    # joltages = [0] * len(joltage_requirements)
    buttons = [
        [int(c.replace("(", "").replace(")", "")) for c in b.split(",")]
        for b in _buttons
    ]  # list of indexes that a button toggles

    # BFS to find minimum button presses to reach goal
    initial_state = tuple(lights)
    queue = deque([(initial_state, 0)])  # (state, presses)
    visited = {initial_state}
    found = False
    while queue and not found:
        state, presses = queue.popleft()
        for button in buttons:
            new_state = list(state)
            for idx in button:
                new_state[idx] ^= 1  # toggle light
            new_state_tuple = tuple(new_state)
            if new_state_tuple not in visited:
                if all(
                    (new_state[i] == 1) == (i in goal_indexes)
                    for i in range(len(new_state))
                ):
                    a += presses + 1
                    found = True
                    break
                visited.add(new_state_tuple)
                queue.append((new_state_tuple, presses + 1))

    log.info(f"Machine goal: {goal_indexes}")
    log.info(f"Available button presses: {buttons}")
    log.info(f"Minimum presses to reach goal: {presses}")


print("answer_a:", a)

# for b we need to consider the joltage requirements as well

for machine in machines:
    _goal = machine.split("]")[0].replace("[", "")
    light_on_goal_indexes = [i for i, c in enumerate(_goal) if c == "#"]
    lights = [0] * len(_goal)
    goal_indexes = set(light_on_goal_indexes)
    _buttons = machine.split("]")[1].strip().split()[:-1]
    _joltage = machine.split("]")[-1].strip().split()[-1]  # that is in form { 1,2,3 }
    log.info(f"Joltage requirements: {_joltage}")
    joltage_requirements = _joltage.replace("{", "").replace("}", "").strip().split(",")
    joltage_requirements = [int(j.strip()) for j in joltage_requirements]
    log.debug(f"Joltage requirements: {joltage_requirements}")
    joltages = [0] * len(joltage_requirements)

    buttons = [
        [int(c.replace("(", "").replace(")", "")) for c in b.split(",")]
        for b in _buttons
    ]  # list of indexes that a button toggles

    # BFS to find minimum button presses to reach goal with joltage
    initial_state = (tuple(lights), tuple(joltages))
    queue = deque([(initial_state, 0)])  # (state, presses)
    visited = {initial_state}
    found = False
    while queue and not found:
        (state_lights, state_joltages), presses = queue.popleft()
        for button in buttons:
            new_state_lights = list(state_lights)
            new_state_joltages = list(state_joltages)
            for idx in button:
                new_state_lights[idx] ^= 1  # toggle light
                new_state_joltages[idx] += 1  # increase joltage
            new_state_tuple = (tuple(new_state_lights), tuple(new_state_joltages))
            if new_state_tuple not in visited:
                if all(
                    (new_state_lights[i] == 1) == (i in goal_indexes)
                    for i in range(len(new_state_lights))
                ) and all(
                    new_state_joltages[i] >= joltage_requirements[i]
                    for i in range(len(new_state_joltages))
                ):
                    b += presses + 1
                    found = True
                    break
                visited.add(new_state_tuple)
                queue.append((new_state_tuple, presses + 1))

    log.info(f"Machine goal: {goal_indexes}")
    log.info(f"Available button presses: {buttons}")
    log.info(f"Minimum presses to reach goal with joltage: {presses}")


print("answer_b:", b)

# from aocd import submit; submit(a)
