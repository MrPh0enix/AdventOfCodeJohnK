from collections import defaultdict

with open('test.txt', 'r') as file:
    input = [line.strip() for line in file]

grid = []
for line in input:
    grid.append(list(line))

print(grid)