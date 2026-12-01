from collections import Counter
import heapq

with open('input.txt', 'r') as file:
    input = file.read()
    input = input.split('\n')


input = [int(x) for x in input]


counts = Counter(input)

max_heap = []
k = 3


for element, count in counts.items():

    heapq.heappush(max_heap, (-count, element))

    if len(max_heap) > k:
        heapq.heappop(max_heap)


out = 1

for count, element in max_heap:

    out *= element

print(out)