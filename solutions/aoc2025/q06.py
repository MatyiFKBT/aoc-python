"""
--- Day 6: Trash Compactor ---
https://adventofcode.com/2025/day/6
"""

from aocd import data
from solutions.autoparse import parsed
import math

d = parsed(data)
if d != data:
    print(d)
    print(f"{parsed.n_bytes} bytes/{parsed.n_lines} lines, parsed by {parsed.parser}")

operators = [x for x in d[-1].split(" ") if x.strip() in ("+", "*")]
# print(operators)
remaining = d[:-1]
math_problems = {}
for line in remaining:
    items = line.split(" ")
    numbers = []
    for item in items:
        try:
            number = int(item)
            numbers.append(number)
        except ValueError:
            pass
    for index, number in enumerate(numbers):
        print(index, number)
        if isinstance(number, int):
            if index not in math_problems:
                math_problems[index] = {"operator": None, "numbers": [number]}
            else:
                math_problems[index]["numbers"].append(number)

for index, op in enumerate(operators):
    math_problems[index]["operator"] = op

solutions = {}
for index, problem in math_problems.items():
    if problem["operator"] == "+":
        solutions[index] = sum(problem["numbers"])
    elif problem["operator"] == "*":
        result = 1
        for n in problem["numbers"]:
            result *= n
        solutions[index] = result
    else:
        raise ValueError(f"Unknown operator {problem['operator']}")

a = b = 0
a = sum(solutions.values())
print("answer_a:", a)

# for problem in math_problems.values():
#     print(problem)
#     print("---")
#     new_numbers = []
#     for number in problem["numbers"]:
#         rev = reversed(str(number))
#         # print(f"{number=}, {int("".join(rev))=}")
#         new_numbers.append(int("".join(rev)))
#     print(f"{new_numbers=}")
#     i = 0
#     going = True
#     # while going:
#     # try:
#     x_num = ""
#     x_num_dict = {}
#     for number in new_numbers:
#         for index, char in enumerate(str(number)):
#             if x_num_dict.get(index) is None:
#                 x_num_dict[index] = char
#             else:
#                 x_num_dict[index] += char
#     # print(int("".join([str(x)[-i] for x in new_numbers])))
#     # remove empty strings
#     # x_num_dict = {k: v for k, v in x_num_dict.items() if v != ""}
#     print(x_num_dict)
#     print(f"operator: {problem['operator']}")
#     numbers_to_operate_on = [int(x) for x in x_num_dict.values()]
#     print(numbers_to_operate_on)
#     if problem["operator"] == "+":
#         b += sum(numbers_to_operate_on)
#     elif problem["operator"] == "*":
#         result = 1
#         for n in numbers_to_operate_on:
#             result *= n
#         b += result
#     i += 1
#     #     print(b)
#     # except IndexError:
#     #     going = False


opes = []
problems = []
curr = []
data = data.splitlines()
# rotate the data 90 degrees counter-clockwise
for line in zip(*[line[::-1] for line in data]):
    if all(c == " " for c in line):
        continue
    curr.append(int("".join(line[:-1])))
    if line[-1] != " ":
        opes.append(line[-1])
        problems.append(curr)
        curr = []

totals = [[math.prod, sum][ope == "+"](problem) for ope, problem in zip(opes, problems)]

print("answer_b:", sum(totals))
