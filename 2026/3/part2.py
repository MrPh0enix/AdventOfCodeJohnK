

with open('input.txt', 'r') as file:
    grid = [list(line.strip()) for line in file if line.strip()]



ROWS, COLS = len(grid), len(grid[0])

out = 0

points = []

for r in range(ROWS):
    for c in range(COLS):
        if grid[r][c] == '#':
            points.append((r, c))


for r1, c1 in points:
    for r2, c2 in points:

        if (r1, c1) == (r2, c2):
            continue

        dr = r2 - r1
        dc = c2 - c1

        r3 = r2 - dc
        c3 = c2 + dr

        r4 = r1 - dc
        c4 = c1 + dr

        if (0 <= r3 < ROWS and 0 <= c3 < COLS and 0 <= r4 < ROWS and 0 <= c4 < COLS):
            if grid[r3][c3] == '#' and grid[r4][c4] == '#':
                out += 1


print(out // 4)