"""
--- Day 8: Playground ---
https://adventofcode.com/2025/day/8
"""

from aocd import data


numbers = [int(n) for n in data.replace(",", " ").split()]
x_coords = numbers[0::3]
y_coords = numbers[1::3]
z_coords = numbers[2::3]

[n] = {len(x_coords), len(y_coords), len(z_coords)}
d_sq = {}

for i in range(n):
    for j in range(i + 1, n):
        dx = x_coords[i] - x_coords[j]
        dy = y_coords[i] - y_coords[j]
        dz = z_coords[i] - z_coords[j]
        dist_sq = dx * dx + dy * dy + dz * dz
        d_sq[(i, j)] = dist_sq

components = {i: {i} for i in range(n)}
print(components)
pair = 0

a = b = 0

while True:
    (i, j), _d = d_sq.popitem()
    component = components[i] | components[j]
    for k in component:
        components[k] = component
    pair += 1


# from aocd import submit; submit(a)
