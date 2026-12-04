

with open('input.txt', 'r') as file:
    input = [line.strip() for line in file]

tot = 0


def check_short(line):
    out = len(line)

    for k in range(1, len(line)+1):
        pattern = ['?'] * k
        valid = True

        for i in range(len(line)):
            idx = i % k
            colour = line[i]

            if line[i] == '?':
                continue

            if pattern[idx] == '?':
                pattern[idx] = colour

            if pattern[idx] != line[i]:
                valid = False
                break

        if valid:
            out = k
            break

    return out
            




for line in input:

    tot += check_short(line)



print(tot)

        




