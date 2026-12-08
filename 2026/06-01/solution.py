with open("input") as f:
    lines = [line.strip() for line in f]

from collections import defaultdict

g = defaultdict(set)

for line in lines:
    a, *bs = line.replace("-", ",").split(",")
    for b in bs:
        g[a].add(b)
        g[b].add(a)


current = next(node for node in g if len(g[node]) == 2)
grid = [[current]]
seen = {current}
while True:
    current = next(node for node in g[current] if node not in seen and len(g[node]) < 4)
    grid[-1].append(current)
    seen.add(current)
    if len(g[current]) == 2:
        break

N = len(grid[0])

for _ in range(N - 1):
    row = []
    for node in grid[-1]:
        below = next(iter(g[node] - seen))
        seen.add(below)
        row.append(below)
    grid.append(row)


print(grid[N // 2][N // 2])
