from collections import Counter
import heapq

with open('input.txt', 'r') as file:
    input = file.read()
    input = input.split('\n')


input = [int(x) for x in input]


counts = Counter(input)

min_heap = []
k = 3


for element, count in counts.items():

    heapq.heappush(min_heap, (count, element))

    if len(min_heap) > k:
        heapq.heappop(min_heap)


out = 1

for count, element in min_heap:

    out *= element

print(out)