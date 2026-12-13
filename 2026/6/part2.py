from collections import defaultdict, deque
import math


with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

graph = defaultdict(set)

for line in input:
    x, y = line.split('-')
    y = y.split(',')
    for z in y:
        graph[x].add(z)
        graph[z].add(x)


known = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}



def bfs(start):
    queue = deque([start])
    dist = {start: 0}

    while queue:
        node = queue.popleft()

        for neighbour in graph[node]:
            if neighbour not in dist:
                dist[neighbour] = dist[node] + 1
                queue.append(neighbour)

    return dist




distances = {
    node: bfs(node)
    for node in known
}


candidates = {}

x1, y1 = known["1"]
x2, y2 = known["2"]
x3, y3 = known["3"]



for node in graph:

    d1 = distances["1"][node]
    d2 = distances["2"][node]
    d3 = distances["3"][node]

    possible = set()

    for dx in range(-d1, d1 + 1):

        remaining = d1 - abs(dx)

        for dy in range(-remaining, remaining + 1):

            x = x1 + dx
            y = y1 + dy


            if abs(x - x2) + abs(y - y2) != d2:
                continue

            if abs(x - x3) + abs(y - y3) != d3:
                continue


            possible.add((x, y))


    candidates[node] = possible


    
changed = True

while changed:
    changed = False

    for node in graph:
        for position in list(candidates[node]):

            x, y = position

            for neighbour in graph[node]:
                valid = any(abs(x - nx) + abs(y - ny) == 1 for nx, ny in candidates[neighbour])

                if not valid:
                    candidates[node].remove(position)
                    changed = True
                    break
   


print(candidates["2026"].pop())



        



