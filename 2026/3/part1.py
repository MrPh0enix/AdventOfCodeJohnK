

with open('input.txt', 'r') as file:
    grid = [list(line.strip()) for line in file if line.strip()]


ROWS, COLS = len(grid), len(grid[0])

out = 0

def calcsqrs(row, col):
    tot = 0

    if grid[row][col] != '#':
        return 0

    for i in range(col + 1, COLS):
        if grid[row][i] != '#':
            continue

        side = i - col

        if row + side >= ROWS:
            continue

        # Check bottom-left and bottom-right corners
        if grid[row + side][col] == '#' and grid[row + side][i] == '#':
            tot += 1

    return tot




for row in range(ROWS):
    for col in range(COLS):
        out += calcsqrs(row, col)

print(out)