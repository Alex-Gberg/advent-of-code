pattern = "roygbv"
program = input()

distance = 0
pos = 0
for step in program:
    pos = (pos + 1) % len(pattern)
    distance += 1

    while (pattern[pos] != step):
        pos = (pos + 1) % len(pattern)
        distance += 1

print(distance)