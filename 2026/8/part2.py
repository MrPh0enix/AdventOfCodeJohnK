
import math

Seed = 'kpscdgjf'
P_start = 100000000000000 + 1449
P_end = 16

# Seed=  'abcde'
# P_start = 100000000000000 + 60
# P_end = 8

seed_len = len(Seed)


def find_let(P):

    if P < seed_len:
        return Seed[P]

    N = (math.isqrt(1 + 8 * (P - seed_len)) + 1) // 2

    L = seed_len + ((N - 1) * N) // 2

    P_old = 2 * N - 2 - (P - L)

    return find_let(P_old)


out = ''

for P in range(P_start - 1, P_start + P_end - 1):
    out += find_let(P)

print(out)
