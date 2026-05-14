from collections import Counter
from colors import colors

count = Counter(colors)

sorted_colors = sorted(count.items(), key=lambda x: x[1])

middle = len(sorted_colors) // 2

print("Median color:", sorted_colors[middle])
