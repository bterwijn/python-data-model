import memory_graph as mg
import copy

a = [ [1, 2], [3, 4] ]
c1 = a
c2 = copy.copy(a)  # equivalent to: a.copy() list(a) a[:]
c3 = copy.deepcopy(a)

mg.render(locals(), "copying1.png")

a.append( [5, 6] )  # changing first value only affect `c1`
a[0].append(200)    # changing nested value affect both `c1` and `c2`
print(f'{c1=}\n{c2=}\n{c3=}')

mg.render(locals(), "copying2.png")
