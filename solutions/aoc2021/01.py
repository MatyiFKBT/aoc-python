from aocd.models import Puzzle

p = Puzzle(day=1, year=2021)
data = [int(x) for x in p.input_data.strip().splitlines()]

c = 0 #1 if data[0]<data[1] else 0
for idx, item in enumerate(data[1:]):
    if item > data[idx]:
        c += 1
# print(c)
p.answer_a = c
