
import sympy as sp

with open('input.txt', 'r') as file:
    input = [line.strip() for line in file if line.strip()]

locs = {}
inst_for_unkwn = {}

equations = []
variables = {}


def get_var(loc, axis):
    key = (loc, axis)

    if key not in variables:
        variables[key] = sp.Symbol(f"{loc}_{axis}")

    return variables[key]


for inst in input:

    if 'between' in inst:
        s = inst.split(' ')
        # inst_for_unkwn[s[0]] = ('B', s[-3], s[-1])
        p1, p2 = s[-3], s[-1]
        
        equations.append(2*get_var(s[0], 'x') - get_var(p1, 'x') - get_var(p2, 'x'))
        equations.append(2*get_var(s[0], 'y') - get_var(p1, 'y') - get_var(p2, 'y'))


    elif 'at' in inst:
        s = inst.split(' ')
        t = s[-1].split(',')
        # locs[s[0]] = (int(t[0]), int(t[1]))
        x, y = int(t[0]), int(t[1])
        
        equations.append(get_var(s[0], 'x') - x)
        equations.append(get_var(s[0], 'y') - y)
        

    elif 'from' in inst:
        s = inst.split(' ')
        t = s[2].split(',')
        # inst_for_unkwn[s[0]] = ('F', s[-1], int(t[0]), int(t[1]))

        equations.append(get_var(s[0], 'x') - get_var(s[-1], 'x') - int(t[0]))
        equations.append(get_var(s[0], 'y') - get_var(s[-1], 'y') - int(t[1]))



unknowns = list(variables.values())
solution_set = sp.linsolve(equations, unknowns)

solution = next(iter(solution_set))
solution_dict = dict(zip(unknowns, solution))

x = solution_dict[get_var('X', 'x')]
y = solution_dict[get_var('X', 'y')]

print(x, y)




