grid = []

while True:
    try:
        grid.append(input())
    except EOFError:
        break


square_count = 0
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] != "#":
            continue

        for row_prime in range(row+1, len(grid)):
            if grid[row_prime][col] != "#":
                continue

            square_length = row_prime - row

            if col+square_length >= len(grid[0]):
                break

            if grid[row][col+square_length] == "#" and grid[row_prime][col+square_length] == "#":
                square_count += 1

print(square_count)

