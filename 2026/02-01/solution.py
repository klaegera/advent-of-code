with open("input") as f:
    lines = [line.strip() for line in f]

colors = {c: i for i, c in enumerate("roygbv")}

result = last = 0
for c in lines[0]:
    color = colors[c]
    if color <= last:
        result += 6
    result += color - last
    last = color

print(result)
