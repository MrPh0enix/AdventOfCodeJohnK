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



def bfs(graph, start):
    queue = deque([(start, 0)])
    visited = {start}
    max_dist = 0

    while queue:
        node, dist = queue.popleft()

        max_dist = max(max_dist, dist)

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, dist + 1))

    return max_dist




centre = None
min_max_dist = float('inf')

for node in graph:
    max_dist = bfs(graph, node)

    if max_dist < min_max_dist:
        min_max_dist = max_dist
        centre = node


print(centre)
        



