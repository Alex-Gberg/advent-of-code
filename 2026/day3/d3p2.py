grid = []

while True:
    try:
        grid.append(input())
    except EOFError:
        break


square_count = 0
for row in range(len(grid)):
    for col in range(len(grid[0])):
        for square_length in range(1, min(len(grid)-1-row, len(grid[0])-1-col)+1):
            for corner in range(square_length):
                if (grid[row][col+corner] == "#" and 
                    grid[row+corner][col+square_length] == "#" and 
                    grid[row+square_length][col+square_length-corner] == "#" and
                    grid[row+square_length-corner][col] == "#"):
                    square_count += 1

print(square_count)

