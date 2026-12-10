from collections import defaultdict

with open('input.txt', 'r') as file:
    input = file.read().strip()

ct = defaultdict(int)
for let in input:
    ct[let] += 1

seq = ['r', 'v', 'b', 'g', 'y', 'o']


tot = 0
curr = 'r'


for _ in range(len(input)):
    idx = seq.index(curr)
    priority = seq[idx:] + seq[:idx]

    for i, let in enumerate(priority):

        if ct[let] > 0:
            ct[let] -= 1
            tot += 6 - i
            curr = let

            break
    
    



print(tot)
    