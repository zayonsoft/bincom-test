from collections import Counter
from colors import colors

count = Counter(colors)

mode_color = count.most_common(1)[0]

print("Closest equivalent to mean:", mode_color[0])
