from collections import Counter
from colors import colors

count = Counter(colors)

most_worn = count.most_common(1)

print("Most worn color:", most_worn[0][0])
print("Frequency:", most_worn[0][1])
