import random

binary = "".join(random.choice(["0", "1"]) for _ in range(4))

decimal = int(binary, 2)

print(f"Binary: {binary}")
print(f"Decimal: {decimal}")
