from cs50 import get_int

# Prompt for height until valid input
while True:
    height = get_int("Height: ")
    if 1 <= height <= 8:
        break

# Print right-aligned pyramid
for i in range(1, height + 1):
    print(" " * (height - i) + "#" * i)