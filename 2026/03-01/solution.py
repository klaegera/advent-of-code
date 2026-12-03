with open("input") as f:
    lines = [line.strip() for line in f]

from itertools import combinations

tree_lists = []
for line in lines:
    tree_lists.append([])
    for x, char in enumerate(line):
        if char == "#":
            tree_lists[-1].append(x)

tree_sets = [set(l) for l in tree_lists]

result = 0
for row, trees in enumerate(tree_lists):
    for x1, x2 in combinations(trees, 2):
        side = x2 - x1
        if row + side < len(tree_sets):
            tree_set = tree_sets[row + side]
            result += x1 in tree_set and x2 in tree_set

print(result)
