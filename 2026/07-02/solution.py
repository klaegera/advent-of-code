with open("input") as f:
    lines = [line.strip() for line in f]

import re

pattern = re.compile(
    r"(.+) is ((at (\d+),(\d+))|((.+),(.+) from (.+))|(between (.+) and (.+)))"
)

from sympy import *

syms = {}


def sym(name, coord):
    if (name, coord) not in syms:
        syms[(name, coord)] = symbols(f"{name}_{coord}")
    return syms[(name, coord)]


eqs = []

for line in lines:
    t, _, _, x, y, _, dx, dy, dt, _, b1, b2 = pattern.fullmatch(line).groups()
    if x:
        eqs.append(sym(t, "x") - int(x))
        eqs.append(sym(t, "y") - int(y))
    elif dx:
        eqs.append(sym(t, "x") - int(dx) - sym(dt, "x"))
        eqs.append(sym(t, "y") - int(dy) - sym(dt, "y"))
    else:
        eqs.append(sym(t, "x") * 2 - sym(b1, "x") - sym(b2, "x"))
        eqs.append(sym(t, "y") * 2 - sym(b1, "y") - sym(b2, "y"))

sol = list(linsolve(eqs, list(syms.values())))[0]
result = dict(zip(syms.values(), sol))

print(f"{result[sym('X', 'x')]},{result[sym('X', 'y')]}")
