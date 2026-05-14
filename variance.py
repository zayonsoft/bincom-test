from collections import Counter
from colors import colors

color_map = {
    "RED": 1,
    "BLUE": 2,
    "GREEN": 3,
    "YELLOW": 4,
    "BROWN": 5,
    "WHITE": 6,
    "PINK": 7,
    "ORANGE": 8,
    "CREAM": 9,
    "BLACK": 10,
}

values = [color_map[c] for c in colors]

mean = sum(values) / len(values)

variance = sum((x - mean) ** 2 for x in values) / len(values)

print("Variance:", variance)
