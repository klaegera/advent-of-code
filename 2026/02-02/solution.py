with open("input") as f:
    lines = [line.strip() for line in f]

# assuming all colors present
result = 6 * len(lines[0]) - 5

print(result)
