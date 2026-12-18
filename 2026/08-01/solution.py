with open("input") as f:
    lines = [line.strip() for line in f]

seed, start, length = (line.split(": ")[1] for line in lines)
start, length = int(start), int(length)

for step in range(1, 999):
    seed += seed[step - 1 : 2 * step - 1][::-1]
    if len(seed) >= start + length:
        break

print(seed[start - 1 : start - 1 + length])
