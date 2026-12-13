from collections import deque


with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]
    input = input[0].split(' ')
    instructions = [x.strip('[]') for x in input]



def parse_inp(inp, val):

    if inp.startswith('*'):
        out = val * int(inp[1:])
        
    elif inp == 'oct':
        out = int(oct(val)[2:])
        
    elif '->' in inp:
        old, new = inp.split('->')
        out = int(str(val).replace(old, new))
    
    elif inp == 'bksp':
        out = val // 10

    elif inp.startswith('/'):
        out = val // int(inp[1:])

    else:
        if val == 0:
            out = int(inp)
        else:
            out = int(str(val) + inp)

    if len(str(out)) > 4:
        return val
    else:
        return out


out = set()
out.add(0)
queue = deque([0])

while queue:
    val  = queue.popleft()

    for inst in instructions:
        new_val = parse_inp(inst, val)

        if new_val not in out:
            out.add(new_val)
            queue.append(new_val)


        
print(sum(out))