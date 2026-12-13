from collections import defaultdict

with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]


locs = defaultdict(tuple)
inst_for_unkwn = defaultdict(tuple)


for inst in input:

    if 'between' in inst:
        s = inst.split(' ')
        inst_for_unkwn[s[0]] = ('B', s[-3], s[-1])

    elif 'at' in inst:
        s = inst.split(' ')
        t = s[-1].split(',')
        locs[s[0]] = (int(t[0]), int(t[1]))
        # inst_for_unkwn[s[0]] = ('K', int(t[0]), int(t[1]))

    elif 'from' in inst:
        s = inst.split(' ')
        t = s[2].split(',')
        inst_for_unkwn[s[0]] = ('F', s[-1], int(t[0]), int(t[1]))


def traverse(inst):
    if inst in locs:
        return locs[inst]
    else:
        l = inst_for_unkwn[inst]
        if l[0] == 'B':
            t1, t2 = traverse(l[1]), traverse(l[2])
            x = (t1[0] + t2[0]) / 2
            y = (t1[1] + t2[1]) / 2
            locs[inst] = (x, y)
        elif l[0] == 'F':
            t1 = traverse(l[1])
            x = t1[0] + l[2]
            y = t1[1] + l[3]
            locs[inst] = (x, y)

    return locs[inst]



# print(traverse('X'))

print(inst_for_unkwn['H'])
print(locs['H'])







    

    


        




