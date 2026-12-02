"""
--- Day 2: Fulminating Farmland ---
https://adventofcode.com/2026/day/2
"""

from aocd import data

chars = list(data)
distances_forward = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def calculate_distance(characters):
    distance_total = 0
    previous_char = "r"
    for next_letter in characters:
        # calculate distance from previous char
        distance = distances_forward[next_letter] - distances_forward[previous_char]

        previous_char = next_letter
        distance_total += abs(distance % 6) or 6  # weird solution but works!
    return distance_total


print("answer_a:", calculate_distance(chars))

weights = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
ordered = sorted(chars, key=lambda x: weights[x], reverse=True)

print("answer_b:", calculate_distance(ordered))
