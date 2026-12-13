from itertools import product

with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]
    input = input[0].split(' ')
    instructions = [x.strip('[]') for x in input]


out = set()

def parse_inp(inp, val):

    if inp.startswith('*'):
        return val * int(inp[1:])

    if inp == 'oct':
        return int(oct(val)[2:])

    if '->' in inp:
        old, new = inp.split('->')
        return int(str(val).replace(old, new))

    if inp == 'bksp':
        return val // 10

    if inp.startswith('/'):
        return val // int(inp[1:])

    if val == 0:
        return int(inp)

    return int(str(val) + inp)




for r in range(4):
    for seq in product(instructions, repeat=r):
        val = 0

        for instruction in seq:
            val = parse_inp(instruction, val)

        out.add(val)


        
print(sum(out))