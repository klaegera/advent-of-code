with open("input") as f:
    lines = [line.strip() for line in f]

from collections import Counter
from math import prod

c = Counter(int(line) for line in lines)
result = prod(k for k, _ in c.most_common()[-3:])

print(result)
