from collections import Counter
from colors import colors

red_count = colors.count("RED")

probability = red_count / len(colors)

print("Probability of Red:", probability)
