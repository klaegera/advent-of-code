with open("input") as f:
    lines = [line.strip() for line in f]

from itertools import combinations

trees = []
for row, line in enumerate(lines):
    for col, char in enumerate(line):
        if char == "#":
            trees.append((row, col))

tree_set = set(trees)

result = 0
for (r, c), (r2, c2) in combinations(trees, 2):
    dr, dc = r2 - r, c2 - c
    result += (
        dc > 0
        and (r + dc, c - dr) in tree_set
        and (r + dc + dr, c - dr + dc) in tree_set
    )

print(result)
