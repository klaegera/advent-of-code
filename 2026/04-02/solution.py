with open("input") as f:
    lines = [line.strip() for line in f]

line = "".join(lines)
result = 0

for length in range(1, len(line) + 1):
    for offset in range(length):
        found = None
        for c in line[offset::length]:
            if c != "?":
                if found and found != c:
                    break
                found = c
        else:
            continue
        break
    else:
        result += length
        break

print(result)
