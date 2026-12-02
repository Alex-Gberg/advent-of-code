from collections import Counter

pattern = "roygbv"
program = input()

counter = Counter()
for step in program:
    counter[step] += 1


distance = 0
last_x = 0
for x in range(len(pattern)):
    count = counter[pattern[-x]]
    if count == 0:
        continue

    distance += len(pattern) - (x - last_x)
    distance += (count-1) * len(pattern)

    last_x = x

print(distance)