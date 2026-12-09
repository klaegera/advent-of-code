with open("input") as f:
    lines = [line.strip() for line in f]

import re
from functools import cache

pattern = re.compile(
    r"(.+) is ((at (\d+),(\d+))|((.+),(.+) from (.+))|(between (.+) and (.+)))"
)

defs = {}


@cache
def find(t):
    return defs[t]()


for line in lines:
    t, _, _, x, y, _, dx, dy, dt, _, b1, b2 = pattern.fullmatch(line).groups()
    if x:
        defs[t] = lambda x=x, y=y: (int(x), int(y))
    elif dx:
        defs[t] = lambda dx=dx, dy=dy, dt=dt: (
            find(dt)[0] + int(dx),
            find(dt)[1] + int(dy),
        )
    else:
        defs[t] = lambda b1=b1, b2=b2: (
            (find(b1)[0] + find(b2)[0]) // 2,
            (find(b1)[1] + find(b2)[1]) // 2,
        )

print(find("SHOVEL"))
