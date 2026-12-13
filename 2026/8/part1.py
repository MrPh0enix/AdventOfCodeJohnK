Seed = 'kpscdgjf'
P_start =  1449
P_end = 16

# Seed = 'abcde'
# P_start =  60
# P_end = 8

step = 0

while True:

    Seed += Seed[step:2*step+1][::-1]

    if len(Seed) >= P_start + P_end + 1:
        break

    step += 1


print(Seed[P_start-1: P_start-1+P_end])



