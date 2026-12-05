with open("input") as f:
    lines = [line.strip() for line in f]

import re
from itertools import product

pattern = re.compile(r"(\d)|(\*\d)|(/\d)|(\d->\d)|(oct)|(bksp)")

ops = []
for button in lines[0].split():
    button = button[1:-1]
    match pattern.fullmatch(button).lastindex:
        case 1:
            ops.append(lambda x, b=button: x * 10 + int(b))
        case 2:
            ops.append(lambda x, b=button: x * int(b[1]))
        case 3:
            ops.append(lambda x, b=button: x // int(b[1]))
        case 4:
            ops.append(lambda x, b=button: int(str(x).replace(b[0], b[-1])))
        case 5:
            ops.append(lambda x: int(oct(x)[2:]))
        case 6:
            ops.append(lambda x: x // 10)

result = set([0])
while True:
    before = len(result)
    for op in ops:
        for x in list(result):
            new = op(x)
            if len(str(new)) <= 4:
                result.add(new)
    if len(result) == before:
        break

print(sum(result))
