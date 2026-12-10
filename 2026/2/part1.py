
with open('input.txt', 'r') as file:
    input = file.read()
    input = list(input)

seq = ['r', 'o', 'y', 'g', 'b', 'v']

i = 0

tot = 0

for let in input:

    step = 0

    while True:

        if i > (len(seq) - 1):
            i = 0

        if let == seq[i]:
            tot += step + 1
            i += 1
            break

        step += 1
        i += 1


print(tot - 1)
    