with open("input") as f:
    lines = [line.strip() for line in f]

seed, start, length = (line.split(": ")[1] for line in lines)
start, length = int(start) + 100000000000000, int(length)

from math import sqrt


def dp(index):
    k = index - len(seed)
    if k < 0:
        return seed[k]
    step = int(-0.5 + sqrt(0.25 + 2 * k)) + 1
    offset = step * (step + 1) // 2 - k - 1
    return dp(step + offset - 1)


print("".join(dp(i) for i in range(start - 1, start + length - 1)))
